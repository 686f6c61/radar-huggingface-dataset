# LatentWraith/Puppet-166M

## Resumen

Puppet-166M es un modelo de lenguaje causal de 166 millones de parametros desarrollado por LatentWraith, un autor independiente, que combina modulos Mamba2 (state space model, SSM) con una arquitectura experimental de generacion de pesos escalonada (*Stepped Weight Generation*) mediante hiperredes. El objetivo del proyecto es explorar si una arquitectura sin atencion, que genera matrices de pesos especificas para cada vector latente en lugar de usar pesos fijos, puede competir con transformers convencionales de tamano similar.

Es un modelo de investigacion, no de produccion: se entreno desde inicializacion aleatoria durante aproximadamente 3.500 millones de tokens de FineWeb (seccion de 2018), alcanzando una perdida de validacion de 3,425 nats y un 28,73 % en HellaSwag. Con 166 millones de parametros, licencia MIT y pesos en formato PyTorch (`.pth`), su relevancia es fundamentalmente academica: documenta de forma transparente los compromisos de diseno de la generacion de pesos (coste parametrico cubicamente creciente) y una solucion practica para mitigarlo mediante bloques densos escalonados mas una matriz de permutacion (*shuffle*).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: Mamba2 (SSM) + generacion de pesos escalonada con hiperred, sin atencion |
| Parametros totales | 166 millones (166 x 10^6) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (no se publican checkpoints cuantizados) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | PyTorch (.pth); definicion del modelo en `main.py` |

## Arquitectura y entrenamiento

La arquitectura parte de la idea de *Weight Generation*: en lugar de aplicar una matriz de pesos fija, un generador de pesos produce una matriz y un vector de sesgo especificos para el vector latente actual. El problema conocido de este enfoque es su coste: generar una matriz D x D requiere una matriz D x D^2, es decir, D^3 parametros por capa. Una iteracion previa del autor con generacion de pesos completa se estanco en una perdida de validacion de ~3,69 nats con debil retencion de contexto.

Puppet-166M resuelve esto escalonando la generacion. Cada `Block` contiene varios `Bundle`, y cada uno incluye, en orden, un modulo Mamba2, un generador de pesos y una matriz de permutacion (*shuffle*). El generador solo produce una fraccion de la matriz completa D^2, controlada por `matrix_div` (D_m): el latente se divide en D_m secciones y cada una se multiplica por una matriz (D/D_m) x (D/D_m) generada, lo que equivale a aplicar una matriz con bloques densos en la diagonal. La matriz de permutacion permite que la informacion de distintas secciones del latente interactue entre transformaciones secuenciales, corrigiendo la limitacion de los bloques independientes. Asi se puede intercalar mas modulos Mamba2 de mezcla de contexto manteniendo una transformacion D x D completamente generada.

El entrenamiento uso aproximadamente 3.500 millones de tokens de shards de la seccion de 2018 de HuggingFaceFW/fineweb (dataset de ~5.000 millones de tokens, muestreado aleatoriamente), 14.000 pasos de optimizador, AdamW con betas (0,9, 0,95), batch efectivo de 524.288 tokens y tasa de aprendizaje 1e-4 con decaimiento lineal al final (esquema WSD). No se menciona RLHF, DPO ni ajuste por instrucciones: es un modelo base preentrenado.

## Capacidades

- Generacion de texto autoregresiva en ingles como modelo de lenguaje causal.
- Modelado de contexto mediante modulos Mamba2 (SSM), sin mecanismo de atencion.
- Capacidad experimental de generacion de pesos dependiente del latente (hiperred).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta modo de razonamiento (*thinking*) ni capacidades de vision o audio.
- Multilingue: no; solo ingles.
- No es un modelo ajustado por instrucciones; no se garantiza seguimiento de instrucciones.

## Casos de uso

- Investigacion academica sobre arquitecturas SSM: sirve como referencia reproducible para estudiar el compromiso entre coste parametrico y expresividad en generacion de pesos, con codigo de definicion (`main.py`) y pesos disponibles.
- Experimentos de ablacion sobre `matrix_div`: permite variar el numero de secciones D_m y medir el efecto en perdida de validacion y retencion de contexto, algo directamente relacionado con el diseno propuesto.
- Prototipado de modelos de lenguaje pequenos sin atencion: util para validar pipelines de entrenamiento con Mamba2 en entornos de bajo presupuesto (3.500 millones de tokens en un mes de entrenamiento intermitente).
- Evaluacion comparativa de benchmarks de modelos pequenos: su tabla publicada de HellaSwag, PIQA, WinoGrande y Arc Easy permite contrastar metodologias de evaluacion con Pythia-160M y GPT-2 Small.
- Docencia y divulgacion: ejemplo didactico de hiperredes y generacion de pesos, con documentacion transparente de decisiones de diseno y errores de entrenamiento (sesgo temporal por usar solo la seccion de 2018 de FineWeb).
- Generacion de texto exploratoria en ingles: completado de texto de baja exigencia en entornos de investigacion, nunca como sustituto de un modelo ajustado por instrucciones en produccion.

## Benchmarks y rendimiento

Datos publicados en la model card (exactitud como `acc_norm` cuando esta disponible, si no `acc`):

| Modelo | HellaSwag | PIQA | WinoGrande | Arc Easy | Parametros | Tokens de entrenamiento |
|---|---|---|---|---|---|---|
| Puppet-166M | 28,73 % | 61,04 % | 51,22 % | 34,18 % | 166 x 10^6 | 3,5 x 10^9 |
| Pythia-160M | 31,40 % | 61,64 % | 53,12 % | 39,65 % | 160 x 10^6 | 300 x 10^9 |
| GPT-2 Small | 31,14 % | 62,51 % | 51,62 % | 39,48 % | 124 x 10^6 | 10 x 10^9 |

Puppet-166M queda por detras de ambos modelos comparables pese a tener mas parametros, con la mayor diferencia en Arc Easy (5,47 puntos porcentuales frente a Pythia-160M). El autor atribuye parte del resultado al menor volumen de tokens de entrenamiento y al sesgo temporal del dataset. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): ~0,66 GB solo de pesos, mas activaciones y estados de Mamba2; en fp16/bf16, ~0,33 GB de pesos.
- Cabe holgadamente en cualquier GPU consumer con 4 GB o mas de VRAM (GTX 1650, RTX 3050, RTX 4060, RTX 4090), asi como en CPU.
- GPU recomendadas para entrenamiento o experimentacion: no hay datos especificos; por el tamano y los 14.000 pasos con batch de 524.288 tokens, el autor menciona limitaciones de computo, lo que sugiere GPUs consumer o de gama media.
- Opciones de despliegue: los pesos estan en `.pth` con la definicion en `main.py`, por lo que la carga requiere ejecutar codigo propio del repositorio; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI (todos ellos no disponibles para esta arquitectura).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HellaSwag | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Puppet-166M | 166 M | No disponible | 28,73 % | MIT | Pesos `.pth` y codigo en HF |
| Pythia-160M | 160 M | 2048 tokens (estandar de la familia) | 31,40 % | Apache 2.0 | Suite completa de checkpoints en HF |
| GPT-2 Small | 124 M | 1024 tokens | 31,14 % | MIT | Pesos en HF, amplio ecosistema |

Puppet-166M es la unica de las tres alternativas sin atencion y con generacion de pesos; las otras dos son transformers clasicos con mucho mayor volumen de entrenamiento (300.000 millones y 10.000 millones de tokens respectivamente), lo que explica en parte la brecha de rendimiento.

## Limitaciones y advertencias

- Rendimiento inferior a modelos mas pequenos como Pythia-160M y GPT-2 Small en todos los benchmarks publicados.
- Entrenado con solo 3.500 millones de tokens, muy por debajo de lo habitual en modelos comparables; el propio autor lo califica de entrenamiento ineficiente.
- Sesgo temporal: el dataset proviene exclusivamente de la seccion de 2018 de FineWeb, lo que introduce sesgo hacia contenidos de ese ano.
- Solo ingles; sin capacidades multilingues documentadas.
- No es un modelo ajustado por instrucciones ni por preferencias humanas (sin RLHF/DPO); no debe usarse como asistente conversacional.
- Riesgo de alucinacion elevado por el bajo volumen de entrenamiento y la perdida de validacion de 3,425 nats.
- Longitud de contexto no documentada; la retencion de contexto se describe como debil en la iteracion previa del proyecto.
- Licencia MIT permisiva para uso comercial, pero el modelo es experimental y no apto para produccion.
- La carga requiere la implementacion propia del repositorio (`main.py`); no hay soporte en frameworks de inferencia estandar.
- Proyecto de un solo autor, sin mantenimiento garantizado ni comunidad establecida (0 descargas, 2 likes en el momento de la consulta).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LatentWraith/Puppet-166M
- Paper de Mamba: https://arxiv.org/abs/2312.00752
- Paper de Attention Is All You Need: https://arxiv.org/abs/1706.03762
- Paper de HyperNetworks (Weight Generation): https://arxiv.org/abs/1609.09106
- Dataset FineWeb: https://huggingface.co/datasets/HuggingFaceFW/fineweb
- GPT-2 Small: https://huggingface.co/openai-community/gpt2
- Pythia-160M: https://huggingface.co/EleutherAI/pythia-160m

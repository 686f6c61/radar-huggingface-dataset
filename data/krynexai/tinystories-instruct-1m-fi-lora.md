# KrynexAI/TinyStories-Instruct-1M-FI-LoRA

## Resumen

TinyStories-Instruct-1M-FI-LoRA es un adaptador LoRA publicado por KrynexAI sobre el modelo base roneneldan/TinyStories-Instruct-1M, un transformer de tipo GPT-Neo de aproximadamente 1 millón de parámetros orientado a la generación de historias cortas sintéticas. El adaptador ajusta el modelo base para generar texto en finés a partir de datos completamente sintéticos.

El elemento diferencial de esta ficha no es el rendimiento, sino el proceso de entrenamiento: el adaptador se entrenó íntegramente en NumPy puro, sin PyTorch, durante 103,3 minutos en la CPU de un teléfono móvil. Se trata, por tanto, de una pieza experimental y de bajo coste que explora los límites de la instrucción y la adaptación de idioma en modelos de un solo millón de parámetros.

Su relevancia es limitada para producción: el propio autor advierte de que la calidad en finés es limitada y los datos son 100 % sintéticos. Es útil como referencia técnica para experimentos de entrenamiento sin dependencias de frameworks de deep learning y como ejemplo de adaptación ligera de pesos (r=16, alpha=32) sobre un modelo base diminuto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-Neo (transformer decoder-only) con adaptador LoRA; No se especifica si es MoE |
| Parametros totales | Modelo base de aproximadamente 1M; parametros del adaptador no disponibles |
| Parametros activos | No disponible (no consta que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Finés (fi) |
| Licencia | No disponible |
| Formato de pesos | Safetensors (formato PEFT/LoRA); uso mediante la librería `peft` |
| Modelo base | roneneldan/TinyStories-Instruct-1M |
| Hiperparametros LoRA | r=16, alpha=32 |
| Modulos objetivo | q_proj, k_proj, v_proj, out_proj, c_fc, c_proj |
| Dataset de entrenamiento | jejeso/suomi-synth-instruct-250k (24.500 ejemplos, 1 época) |
| Pérdida de validación | 11,5522 -> 3,7831 |
| Tiempo de entrenamiento | 103,3 minutos en CPU de un móvil |
| Framework | NumPy puro (sin PyTorch) |

## Arquitectura y entrenamiento

El modelo base TinyStories-Instruct-1M es un transformer decoder-only de la familia GPT-Neo, con aproximadamente 1 millón de parámetros, diseñado por Ronen Eldan et al. para demostrar que los modelos diminutos pueden generar historias coherentes cuando se entrenan con datos de alta calidad y vocabulario acotado. El adaptador LoRA añade matrices de bajo rango (r=16, alpha=32) en los módulos de atención y feed-forward (q_proj, k_proj, v_proj, out_proj, c_fc, c_proj).

El entrenamiento se realizó en NumPy puro, sin PyTorch, sobre un subconjunto de 24.500 ejemplos del dataset jejeso/suomi-synth-instruct-250k durante una sola época. La pérdida de validación descendió de 11,5522 a 3,7831 en 103,3 minutos de cómputo en la CPU de un teléfono. No se documentan datos sobre número total de tokens, composición exacta del dataset ni uso de RLHF o DPO.

## Capacidades

- Generación de texto en finés a partir de instrucciones, heredando la capacidad instruct del modelo base.
- Generación de historias cortas y continuaciones narrativas de estilo TinyStories.
- Adaptación de idioma mediante LoRA sobre un modelo base entrenado originalmente en inglés.
- Inferencia mediante la API de PEFT (`PeftModel.from_pretrained`).
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documentan capacidades de visión, audio ni modo thinking.
- Capacidades multilingües no documentadas más allá del finés declarado.

## Casos de uso

- Generación de microhistorias sintéticas en finés para investigación: el modelo puede producir cuentos breves a partir de instrucciones simples, útiles como material de aumento de datos en experimentos de bajo presupuesto.
- Banchmark de entrenamiento en NumPy: sirve como referencia reproducible para validar implementaciones de entrenamiento LoRA sin PyTorch en entornos con recursos muy limitados.
- Prototipos educativos de ajuste fino: permite ilustrar en un aula o tutorial el flujo completo de LoRA (configuración r/alpha, módulos objetivo y evaluación de pérdida) con un coste de cómputo mínimo.
- Pruebas de despliegue ligero en dispositivos edge: al apoyo en un modelo de 1M de parámetros, puede cargarse en entornos con RAM mínima para experimentar con inferencia local en CPU.
- Evaluación de transferencia de idioma: útil para estudiar cuánto finés adquiere un modelo de 1M con 24.500 ejemplos sintéticos y una época.
- Generación de prompts de relleno para pipelines de pruebas: puede usarse para producir texto sintético en finés en tests de integración de aplicaciones de procesamiento de lenguaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único dato de evaluación proporcionado es la pérdida de validación (11,5522 -> 3,7831).

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; el modelo base ronda 1M de parámetros y el adaptador LoRA añade un coste mínimo.
- GPU recomendadas: cualquier GPU consumer es sobredimensionada; el modelo se entrenó y ejecutó en CPU (CPU de un teléfono móvil).
- Compatibilidad con consumer GPU: sí, cabe en cualquier GPU (incluso integrada) y en CPU.
- Opciones de despliegue: no se documentan opciones específicas; el uso oficial es vía `transformers` + `peft`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, y dado el formato PEFT/safetensors la integración más directa es con la librería PEFT.
- Latencia y throughput estimados: no disponibles; el tiempo de entrenamiento (103,3 min para 24.500 ejemplos en CPU de móvil) da una referencia cualitativa de que la inferencia será muy rápida en hardware moderno.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| KrynexAI/TinyStories-Instruct-1M-FI-LoRA | Base aprox. 1M + LoRA | No disponible | No disponible | Hugging Face (27 descargas) |
| roneneldan/TinyStories-Instruct-1M (base) | Aprox. 1M | No disponible en la información disponible | No disponible | Hugging Face |
| jejeso/TinyStories-Instruct-1M-FI (mergido) | Aprox. 1M | No disponible | No disponible | Hugging Face |

No se dispone de datos de rendimiento de los modelos comparables en la información proporcionada, por lo que la comparativa se limita a disponibilidad y linaje; no es posible comparar benchmark a igualdad de condiciones.

## Limitaciones y advertencias

- Calidad en finés limitada: el propio autor lo advierte explícitamente en la model card.
- Datos 100 % sintéticos: el adaptador se entrenó sobre un dataset generado artificialmente, con el riesgo de sesgos y artefactos propios de la generación sintética.
- Modelo experimental y de tamaño diminuto (aprox. 1M de parámetros): capacidad de razonamiento y coherencia muy restringida.
- Licencia no disponible: no se indica licencia para el adaptador, lo que impide verificar condiciones de uso comercial; debe consultarse al autor antes de cualquier explotación.
- Uso de la etiqueta `peft` como librería: requiere `transformers` y `peft` para cargar el adaptador sobre el modelo base; no se documentan otros formatos de despliegue.
- No se documenta longitud de contexto, tipos de cuantización ni idiomas distintos del finés; no es apto para aplicaciones multilingües sin validación adicional.
- Riesgo de alucinación y de generación incoherente por el tamaño del modelo y la naturaleza sintética del entrenamiento.
- Para producción real en finés, se recomienda evaluar alternativas de mayor tamaño y calidad frente a este adaptador.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/KrynexAI/TinyStories-Instruct-1M-FI-LoRA
- Modelo base: https://huggingface.co/roneneldan/TinyStories-Instruct-1M
- Modelo mergido: https://huggingface.co/jejeso/TinyStories-Instruct-1M-FI
- Dataset de entrenamiento: https://huggingface.co/datasets/jejeso/suomi-synth-instruct-250k

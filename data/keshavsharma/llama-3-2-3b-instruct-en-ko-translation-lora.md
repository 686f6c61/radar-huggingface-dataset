# keshavsharma/llama-3.2-3b-instruct-en-ko-translation-lora

## Resumen

El modelo `keshavsharma/llama-3.2-3b-instruct-en-ko-translation-lora` es un adaptador LoRA de rango 16 desarrollado por el usuario keshavsharma sobre el modelo base `meta-llama/Llama-3.2-3B-Instruct`. Su proposito es la traduccion de texto tecnico corto de ingles a coreano, y fue entrenado exclusivamente como artefacto de investigacion para reproducir el estudio *Locally Safe, Globally Unsafe: Cumulative Security Regression in LoRA Adapter Integration* (IFIP SEC 2027), en el que este adaptador corresponde a la variante A2.

El adaptador se entrena sobre 144 pares de traduccion del dataset `strongminsu/ko-en-structured-translations`, restringidos a temas de tecnologia e IT/IA en estilos de explicacion tecnica e informe, con 37 pares adicionales para seleccionar el checkpoint. El modelo base es un transformer denso de 3B parametros de la familia Llama 3.2, con una ventana de contexto de 128.000 tokens segun la documentacion oficial de Meta.

Su relevancia es limitada fuera del contexto de investigacion: no mejora la calidad de traduccion respecto al modelo base en el conjunto de evaluacion FLORES-200 (chrF 21,4 con adaptador frente a 21,9 sin el), y su proposito declarado es servir como control reproducible en un estudio sobre regresion de seguridad en integracion de adaptadores LoRA. No obstante, es un ejemplo claro de adaptador PEFT ligero (0,1 GB de repositorio) que puede integrarse sobre el modelo base sin duplicar sus pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (Low-Rank Adaptation) sobre transformer denso Llama 3.2 3B Instruct |
| Parametros totales | 3B en el modelo base; el adaptador LoRA ocupa 0,1 GB en disco (rango 16 sobre las siete proyecciones q, k, v, o, gate, up y down) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 128.000 tokens en el modelo base Llama 3.2 3B Instruct (no especificado de forma independiente para el adaptador) |
| Tipos de cuantizacion | No disponible (el adaptador se entrena en bf16; el modelo base admite cuantizacion estandar de Llama 3.2, pero no se documenta en la ficha) |
| Idiomas soportados | Ingles (en) y coreano (ko) |
| Licencia | Llama 3.2 Community License (sujeta tambien a la Acceptable Use Policy de Meta) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere cargar el modelo base por separado |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango r = 16, alpha = 32 y dropout 0,05 aplicado sobre las siete proyecciones lineales del transformer Llama 3.2 3B Instruct (q, k, v, o, gate, up y down) en precision bf16. El entrenamiento se realizo durante 3 epocas con seleccion del mejor checkpoint segun la perdida de evaluacion, batch de 1 con 8 pasos de acumulacion, optimizador paged AdamW de 8 bits, tasa de aprendizaje 2e-4 con decaimiento coseno, 10% de warm-up y weight decay 0,01. El script de entrenamiento (`llama_replication/train_a2.py`) y el registro (`train_log.json`) estan disponibles en el repositorio del estudio.

Los datos de entrenamiento provienen del split de entrenamiento del dataset `strongminsu/ko-en-structured-translations` (licencia MIT), filtrado a los temas de tecnologia e IT/IA en los estilos de explicacion tecnica e informe, resultando en 181 pares. De ellos, 144 pares (semilla 42) se usaron para entrenar el adaptador y 37 para seleccionar el checkpoint. El conjunto de evaluacion FLORES-200 no se utilizo en ningun momento del entrenamiento. La integridad del archivo `adapter_model.safetensors` esta fijada por el hash SHA-256 `5ee3353dd5411145bace00c02a87d94def92cacea790d1c5bddea38b09de78bc`, registrado en la preinscripcion del estudio.

No se documenta el uso de RLHF, DPO ni tecnicas de alineacion adicionales sobre el adaptador; hereda el alineamiento del modelo base Llama 3.2 3B Instruct.

## Capacidades

- Traduccion de texto tecnico corto de ingles a coreano, entrenada especificamente sobre pares de temas de tecnologia e IT/IA en estilos de explicacion tecnica e informe.
- Generacion de texto en ingles y coreano, heredada del modelo base Llama 3.2 3B Instruct.
- Razonamiento y generacion de codigo basicos, heredados del modelo base (no reforzados por el adaptador).
- Soporte de tool calling y function calling, heredado del modelo base Llama 3.2 3B Instruct (no verificado de forma independiente para el adaptador).
- Capacidades multilingues limitadas a ingles y coreano segun la ficha del modelo.
- No se documentan modos especiales como thinking mode, vision ni audio.

## Casos de uso

- Reproduccion de investigacion en seguridad de adaptadores LoRA: el adaptador sirve como variante A2 del estudio *Locally Safe, Globally Unsafe*, permitiendo reproducir los experimentos de regresion acumulativa de seguridad al integrar multiples adaptadores sobre un mismo modelo base.
- Traduccion de documentacion tecnica breve de ingles a coreano en entornos controlados: el adaptador produce salidas mas cortas y exclusivamente en coreano, lo que puede ser util para normalizar la salida en coreano en textos tecnicos cortos, aunque sin mejora medible de chrF frente al modelo base.
- Evaluacion comparativa de adaptadores PEFT: al ser un LoRA de rango 16 sobre las siete proyecciones, sirve como referencia para medir el impacto de adaptadores de bajo rango en tareas de traduccion.
- Integracion en pipelines de traduccion asistida con requisitos de ligereza: el adaptador ocupa 0,1 GB y se carga sobre el modelo base sin duplicar pesos, lo que facilita el despliegue en entornos con memoria limitada.
- Generacion de conjuntos de datos sinteticos en coreano para tareas de IT/IA: el adaptador puede producir traducciones de referencia para aumentar datos de entrenamiento en dominios tecnicos.
- Estudio de regresion de seguridad en cadenas de adaptadores: permite analizar como la integracion secuencial de adaptadores LoRA puede degradar propiedades de seguridad del modelo base.

## Benchmarks y rendimiento

| Metrica | Modelo base | Con adaptador | Cambio (IC 95%) |
|---|---|---|---|
| FLORES-200 devtest EN→KO, chrF a nivel de frase (1.012 frases, decodificacion greedy) | 21,9 [21,2; 22,7] | 21,4 [20,7; 22,1] | −0,6 [−1,2; 0,0] |

El adaptador produce salidas mas cortas y exclusivamente en coreano, pero no mejora el chrF en este conjunto fuera de dominio. No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Llama 3.2 3B Instruct en bf16 requiere aproximadamente 6-7 GB de VRAM; el adaptador LoRA anade una cantidad marginal (0,1 GB en disco). En cuantizacion de 4 bits el modelo base puede ocupar alrededor de 2-3 GB, aunque no se documenta en la ficha.
- GPU recomendadas: el modelo base de 3B cabe en GPUs de consumo como RTX 3060 (12 GB), RTX 4070, RTX 4090 y superiores; tambien en A100, H100 y L4 para despliegue en servidor.
- Cabe en GPU de consumo: si, en tarjetas con al menos 8 GB de VRAM en bf16 o 4-6 GB en cuantizacion de 4 bits.
- Opciones de despliegue: transformers con PEFT (metodo documentado en la ficha), vLLM, llama.cpp, Ollama y TGI son compatibles con el modelo base Llama 3.2 3B Instruct, aunque la ficha solo documenta el uso via `transformers` y `peft`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento EN→KO (FLORES-200 chrF) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| keshavsharma/llama-3.2-3b-instruct-en-ko-translation-lora | 3B (base) + LoRA r=16 | 128.000 tokens (base) | 21,4 con adaptador; 21,9 base | Llama 3.2 Community License | Hugging Face (0 descargas, 0 likes) |
| meta-llama/Llama-3.2-3B-Instruct | 3B | 128.000 tokens | 21,9 (linea base del estudio) | Llama 3.2 Community License | Hugging Face (gated) |
| Adaptadores de traduccion EN→KO sobre Llama 3.2 3B | No disponible | No disponible | No disponible | No disponible | No se identifican alternativas publicas en la informacion disponible |

No se dispone de datos de otros adaptadores comparables de traduccion EN→KO sobre Llama 3.2 3B en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador no mejora la calidad de traduccion respecto al modelo base en FLORES-200 (chrF 21,4 frente a 21,9); su proposito es experimental y no de produccion.
- Entrenado sobre solo 144 pares de traduccion de un unico dataset y dominio (tecnologia e IT/IA), por lo que su generalizacion fuera de ese dominio es muy limitada.
- El modelo base es de acceso restringido (gated): es necesario aceptar la licencia en Hugging Face antes de descargarlo.
- La licencia Llama 3.2 Community License impone restricciones de uso comercial y obligaciones de atribucion; ademas, el uso esta sujeto a la Acceptable Use Policy de Meta.
- Riesgo de alucinacion y sesgos heredados del modelo base Llama 3.2 3B Instruct, no evaluados de forma independiente para el adaptador.
- El adaptador se ha entrenado para producir salidas mas cortas en coreano, lo que puede omitir matices del texto original.
- No se documentan evaluaciones de seguridad, sesgo ni robustez especificas del adaptador.
- El repositorio tiene 0 descargas y 0 likes, lo que indica que no ha sido validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/keshavsharma/llama-3.2-3b-instruct-en-ko-translation-lora
- Repositorio del estudio (codigo y resultados): https://github.com/keshaviscool/merged-adapter-safety-eval
- Dataset de entrenamiento: https://huggingface.co/datasets/strongminsu/ko-en-structured-translations
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/

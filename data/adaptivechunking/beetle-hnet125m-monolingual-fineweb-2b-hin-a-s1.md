# AdaptiveChunking/beetle-hnet125m-monolingual-fineweb-2b-hin-a-s1

## Resumen

beetle-hnet125m-monolingual-fineweb-2b-hin-a-s1 es un modelo de lenguaje de 125 millones de parametros desarrollado por AdaptiveChunking dentro del proyecto beetle-hnet. Se trata de un modelo de investigacion centrado en tokenizacion dinamica a nivel de byte (byte-level dynamic chunking) sobre una arquitectura H-Net, no en un asistente conversacional al uso. El objetivo del experimento es evaluar estrategias de segmentacion adaptativa de secuencias de bytes en lugar de tokens subword fijos.

El modelo se entrena sobre un corpus multilingue de 2 mil millones de bytes (15219 pasos x 32 secuencias x 2048 bytes) que cubre doce idiomas: en, de, vi, tr, fi, ru, el, hi, ta, th, zh y my. A pesar de la etiqueta "monolingual" en el nombre, la configuracion de entrenamiento lista esos doce idiomas, lo que sugiere una variante de ablacion concreta dentro de una familia de experimentos. El checkpoint publicado corresponde a la semilla 1 y a un objetivo de ratio con schedule nulo y dechunking por media movil exponencial (ema).

Es relevante ahora porque explora una via alternativa al tokenizador BPE clasico: procesar bytes con chunking aprendido puede reducir el sesgo linguistico del vocabulario y simplificar el preprocesado multilingue. No obstante, con 0 descargas y 0 likes, es un artefacto de investigacion reciente (diciembre de 2026) sin validacion externa publicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | H-Net (hnet), tokenizacion byte-level con dynamic chunking |
| Parametros totales | 124.979.328 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrenado con secuencias de 2048 bytes) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, de, vi, tr, fi, ru, el, hi, ta, th, zh, my (segun configuracion de entrenamiento) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (con pesos atados, mapeados via `tied_weights` en config.json); estado del entrenador en checkpoint.pt |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura H-Net orientada a operar directamente sobre bytes, con un mecanismo de chunking dinamico que agrupa bytes en unidades de longitud variable segun el objetivo de ratio. La decodificacion de chunks usa una media movil exponencial (dechunk=ema). Los pesos estan atados (tied weights): `model.safetensors` almacena cada tensor compartido una sola vez y `config.json` incluye un mapa `tied_weights` que relaciona los nombres eliminados con los almacenados. El repositorio sigue el layout "Beetle-style" con ramas `step-N` en una programacion log2 por fases (0, 1, 2, 4, 6, 8, 16, ..., 2^k) y una rama `main` con los pesos del ultimo paso.

El entrenamiento consistio en 15219 pasos con batch de 32 secuencias de 2048 bytes, sobre un corpus derivado de FineWeb (2b, segun el nombre). El objetivo es de tipo ratio con schedule nulo, semilla 1. No se documenta en la informacion disponible el uso de RLHF, DPO ni datos de preferencias; tampoco se detalla la composicion exacta del dataset mas alla de los idiomas listados. El repositorio incluye sondas de frontera FLORES+ en `probe/` una vez finalizado el entrenamiento, y el estado resumible completo del entrenador en `training_state/checkpoint.pt`.

## Capacidades

- Generacion de texto a nivel de byte con segmentacion adaptativa; el modelo predice sobre unidades de chunk aprendidas.
- Modelado de lenguaje multilingue sobre doce idiomas segun la configuracion de entrenamiento.
- Capacidad de continuar entrenamiento desde checkpoints intermedios gracias al estado resumible incluido.
- Evaluacion de fronteras de chunk mediante las sondas FLORES+ incluidas en el repositorio.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso.
- No se documenta modo thinking, vision ni audio.
- No se documenta una API de chat ni plantilla de instrucciones.

## Casos de uso

- Investigacion en tokenizacion: comparar el chunking dinamico byte-level frente a BPE o SentencePiece en tareas de modelado de lenguaje, usando los checkpoints por fase para analizar la evolucion del aprendizaje.
- Experimentos de multilingueismo sin vocabulario: entrenar o evaluar sobre idiomas con escrituras diversas (hindi, tamil, tailandes, chino, birmano) sin depender de un vocabulario subword sesgado hacia el ingles.
- Analisis de fronteras de segmentacion: utilizar las sondas FLORES+ incluidas para estudiar como el modelo delimita chunks en distintos idiomas y longitudes.
- Reproduccion de experimentos: reanudar el entrenamiento desde `training_state/checkpoint.pt` en la rama deseada para replicar resultados con la semilla 1.
- Baseline para arquitecturas H-Net: servir como punto de comparacion de 125M parametros en estudios de eficiencia frente a transformers clasicos.
- Prototipado de pipelines byte-level: integrar el modelo en herramientas de investigacion que necesiten procesar texto crudo sin preprocesado de tokenizador, por ejemplo en corpus ruidosos o con ortografia no estandar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 125M parametros, en precision fp32 el modelo ocupa aproximadamente 0,5 GB de pesos; en fp16/bf16 alrededor de 0,25 GB. El estado del entrenador (`checkpoint.pt`) es mucho mayor y no es necesario para inferencia.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM libre es suficiente para inferencia en fp16; una RTX 3060, RTX 4060 o superior es mas que suficiente.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (GTX 1660 en adelante, con margen).
- Opciones de despliegue: al ser un modelo de investigacion con arquitectura no estandar (H-Net con chunking dinamico), no se garantiza compatibilidad con vLLM, llama.cpp, Ollama o TGI. La via documentada es cargar los pesos con PyTorch y el codigo del repositorio beetle-hnet.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| beetle-hnet125m-monolingual-fineweb-2b-hin-a-s1 | 125M | no disponible (entrenado a 2048 bytes) | H-Net byte-level con dynamic chunking | apache-2.0 | Hugging Face, 0 descargas |
| GPT-2 small | 124M | 1024 tokens | Transformer decoder con BPE | MIT (pesos originales) | Amplia, multiples formatos |
| SmolLM-135M | 135M | 2048 tokens | Transformer decoder con tokenizador BPE | apache-2.0 | Amplia, soporte en llama.cpp y transformers |
| Pythia-160M | 160M | 2048 tokens | Transformer decoder con tokenizador GPT-NeoX | apache-2.0 | Amplia, checkpoints por paso |

La comparacion con estos modelos es orientativa por tamano; el modelo de AdaptiveChunking no es directamente intercambiable con ellos porque su tokenizacion y arquitectura son distintas y no se han publicado metricas comparables.

## Limitaciones y advertencias

- Modelo de investigacion sin validacion externa: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de calidad en tareas reales.
- Ausencia de benchmarks publicados: no se puede afirmar su rendimiento relativo frente a transformers de tamano similar.
- El nombre indica "monolingual" pero la configuracion lista doce idiomas; conviene verificar la composicion real del corpus antes de asumir cobertura multilingue equilibrada.
- Riesgo de alucinacion y de generacion incoherente propio de un modelo de 125M entrenado solo con 2 mil millones de bytes, muy por debajo de los volumenes habituales en modelos de produccion.
- Sin plantilla de chat ni ajuste por instrucciones: no es adecuado como asistente conversacional sin trabajo adicional.
- Compatibilidad limitada: la arquitectura H-Net con chunking dinamico probablemente requiera el codigo del repositorio beetle-hnet; no se garantiza su carga en frameworks estandar.
- Licencia apache-2.0 permite uso comercial, pero la falta de evaluacion hace desaconsejable su uso en produccion sin validacion propia.
- El repositorio ocupa 23 GB debido a los multiples checkpoints y estados del entrenador; el despliegue debe descargar solo la rama necesaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AdaptiveChunking/beetle-hnet125m-monolingual-fineweb-2b-hin-a-s1
- Repositorio beetle-hnet: https://github.com/suchirsalhan/beetle-hnet

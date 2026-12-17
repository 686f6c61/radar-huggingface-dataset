# AdaptiveChunking/beetle-hnet125m-monolingual-fineweb-2b-hin-b-s1

## Resumen

`beetle-hnet125m-monolingual-fineweb-2b-hin-b-s1` es un modelo de lenguaje de 125 millones de parametros (124.979.328 exactamente) desarrollado por AdaptiveChunking dentro del proyecto `beetle-hnet`. Se trata de un experimento de investigacion centrado en tokenizacion a nivel de byte con "dynamic chunking": el modelo procesa secuencias de bytes (2048 bytes por paso) en lugar de tokens subword, y utiliza una arquitectura H-Net con un objetivo de entrenamiento denominado `parity`.

El modelo ha sido entrenado sobre el corpus FineWeb-2B con un esquema multilingue que cubre 12 idiomas (en, de, vi, tr, fi, ru, el, hi, ta, th, zh, my), aunque el identificador del repositorio indica una variante "monolingual" orientada al hindi (`hin`). El entrenamiento consta de 15.219 pasos con batch de 32 y secuencias de 2048 bytes, con un schedule de checkpoints en escala log2.

Su relevancia es fundamentalmente metodologica: explora si una arquitectura H-Net con tokenizacion byte-level y chunking dinamico puede competir con transformers clasicos en tareas multilingues, y publica checkpoints intermedios y estado completo del entrenador para reproducibilidad. No es un modelo listo para produccion, sino una pieza de investigacion abierta bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | H-Net (arquitectura `hnet` del proyecto beetle-hnet) |
| Parametros totales | 124.979.328 (~125M) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | 2048 bytes por secuencia de entrenamiento |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | 12 idiomas en entrenamiento: en, de, vi, tr, fi, ru, el, hi, ta, th, zh, my; variante monolingue orientada a hindi (`hin`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con pesos atados almacenados una sola vez; `config.json["tied_weights"]` mapea los nombres eliminados) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura H-Net (una familia de redes jerarquicas orientadas a modelado de secuencias) configurada con `architecture=hnet` y `objective=parity`, segun la model card. La tokenizacion es byte-level con "dynamic chunking": el modelo opera directamente sobre bytes y agrupa dinamicamente en chunks, lo que elimina la dependencia de un vocabulario subword fijo y facilita el soporte de idiomas con escrituras diversas (devanagari, tamil, tailandes, chino, birmano, griego, cirilico, etc.).

El entrenamiento se realizo con `schedule=B`, `dechunk=ema` y semilla 1, durante 15.219 pasos con batch de 32 y 2048 bytes por secuencia, sobre FineWeb-2B. El repositorio publica ramas `step-N` en un schedule log2 (0, 1, 2, 4, 6, 8, 16, ..., 2^k desde el inicio de cada fase del objetivo, mas el paso final), cada una con `model.safetensors`, `config.json`, `training_config.yaml` y el estado completo reanudable del entrenador (`training_state/checkpoint.pt`). La rama `main` contiene los pesos del ultimo paso, `log.jsonl`, `final.json` y sondas de frontera FLORES+ en `probe/` una vez finalizado el run.

## Capacidades

- Generacion de texto a nivel de byte sobre secuencias de hasta 2048 bytes.
- Modelado multilingue en 12 idiomas (latinos, cirilicos, griego, devanagari, tamil, tailandes, chino, birmano).
- Tokenizacion byte-level con chunking dinamico, sin vocabulario subword fijo.
- Checkpoints intermedios reanudables para analisis de dinamica de entrenamiento.
- Sondas de frontera FLORES+ incluidas en la rama `main` tras finalizar el run.
- Soporte de tool calling / function calling: no disponible.
- Capacidades de agentes y razonamiento multi-paso: no disponible.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Investigacion en tokenizacion byte-level: el modelo sirve como referencia para estudiar como el chunking dinamico afecta el rendimiento frente a tokenizadores BPE o SentencePiece en corpus multilingues.
- Analisis de dinamica de entrenamiento: las ramas `step-N` con schedule log2 y el estado completo del entrenador permiten reproducir curvas de aprendizaje y estudiar transiciones entre fases del objetivo `parity`.
- Experimentos de escalado de arquitecturas H-Net: al ser un modelo de 125M con configuracion documentada, es una base para comparar con transformers de tamano equivalente en tareas de modelado de lenguaje.
- Evaluacion multilingue con FLORES+: las sondas de frontera incluidas en `probe/` permiten medir calidad de traduccion o modelado en los 12 idiomas del entrenamiento, especialmente en escrituras no latinas.
- Estudio de idiomas de bajos recursos: la variante orientada a hindi (`hin`) y la cobertura de tamil, tailandes, birmano y chino la hacen util para investigar tokenizacion byte-level en lenguas morfologicamente ricas o con escrituras complejas.
- Reproducibilidad de pipelines de entrenamiento: el repo incluye `training_config.yaml` y `training_state/checkpoint.pt`, lo que permite reanudar o auditar el run completo, algo poco habitual en modelos de investigacion.
- Base para fine-tuning academico: con licencia Apache 2.0 y pesos en safetensors, puede adaptarse a tareas downstream en entornos de investigacion sin restricciones comerciales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 125M de parametros en fp32 serian ~500 MB de pesos, en fp16 ~250 MB y en int8 ~125 MB, mas overhead de activaciones para secuencias de 2048 bytes.
- GPU recomendadas: no disponible; por tamano, cualquier GPU consumer moderna (RTX 3060, RTX 4090) deberia poder cargar el modelo en fp16 o fp32.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU con al menos 2-4 GB de VRAM, aunque no se documenta en la informacion disponible.
- Opciones de despliegue: el repo usa `library_name: pytorch` y pesos en safetensors; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI. La carga se realiza via `huggingface_hub.hf_hub_download` y `torch.load` para el estado del entrenador.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tokenizacion | Licencia | Notas |
|---|---|---|---|---|---|
| beetle-hnet125m-monolingual-fineweb-2b-hin-b-s1 | 125M | 2048 bytes | byte-level con dynamic chunking | Apache 2.0 | Arquitectura H-Net, objetivo `parity`, 12 idiomas |
| GPT-2 small | 124M | 1024 tokens | BPE | MIT | Transformer clasico, ingles principalmente |
| SmolLM-135M | 135M | 2048 tokens | BPE | Apache 2.0 | Transformer, entrenado en web multilingue |
| Pythia-160M | 160M | 2048 tokens | GPT-NeoX BPE | Apache 2.0 | Transformer de investigacion con checkpoints intermedios |

La comparativa se basa en el tamano y la naturaleza de investigacion; no hay datos de benchmarks publicados para el modelo beetle-hnet que permitan comparar rendimiento numerico con estas alternativas.

## Limitaciones y advertencias

- Modelo de investigacion: no hay evidencia de evaluacion downstream ni de uso en produccion; el pipeline no esta definido en el Hub.
- Sesgos conocidos: no disponible; al entrenarse sobre FineWeb-2B hereda los sesgos del corpus web, pero no se documentan analisis especificos.
- Riesgo de alucinacion: no evaluado en la informacion disponible; con 125M de parametros y tokenizacion byte-level, la generacion libre de texto coherente es limitada.
- Limitaciones de contexto: 2048 bytes por secuencia, lo que equivale a menos caracteres que 2048 tokens subword, especialmente en escrituras multibyte (chino, tailandes, devanagari).
- Limitaciones de idioma: aunque el entrenamiento cubre 12 idiomas, el identificador sugiere una variante orientada a hindi; el rendimiento en otros idiomas no esta documentado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo no esta disenado ni validado para produccion.
- Caveat de despliegue: el repo almacena pesos atados una sola vez y requiere consultar `config.json["tied_weights"]` para reconstruir el modelo; no hay scripts de inferencia estandar (pipeline) publicados.
- Tamano del repo: 17.0 GB, debido a los multiples checkpoints `step-N` y al estado completo del entrenador; no es un repo ligero para descarga rapida.
- Sin datos de cuantizacion ni de formatos GGUF/ONNX, lo que limita su uso en herramientas de inferencia locales habituales.
- Fecha de creacion futura en los metadatos (2026-12-17) y cero descargas/me gusta: el modelo es muy reciente y no ha sido validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/AdaptiveChunking/beetle-hnet125m-monolingual-fineweb-2b-hin-b-s1
- Repositorio beetle-hnet: https://github.com/suchirsalhan/beetle-hnet
- FineWeb-2B (corpus de entrenamiento, referencia): no disponible en la informacion proporcionada
- FLORES+ (sondas de evaluacion, referencia): no disponible en la informacion proporcionada

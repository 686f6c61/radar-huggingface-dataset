# Feyd89/NemoChonk-Nano-95B-A7B-Preview-capy-flash

## Resumen

NemoChonk-Nano-95B-A7B-Preview-capy-flash es un artefacto listo para servir del modelo Mistral 5 Nano - NemoChonk 95B (Preview) de Mistral, empaquetado por el usuario Feyd89 para el motor de inferencia capy-flash (v0.18.0 o superior). Se trata de un modelo MoE de 95.000 millones de parámetros totales con 7.000 millones activos por token, en una conversión que preserva las cuantizaciones originales de la release: los expertos enrutados en MXFP4 y las proyecciones de atención, experto compartido, FFN densa y MTP en MXFP8.

El artefacto es relevante porque permite ejecutar un modelo de 95B parámetros en dos GPUs de 16 GB (por ejemplo, dos RTX 5070 Ti) mediante paralelismo tensorial, manteniendo los expertos enrutados en RAM del sistema con una caché VRAM de los más utilizados, decodificación especulativa con capa MTP y hasta 1.048.576 tokens de contexto con la caché KV en RAM. Con capy-flash v0.18.1 o superior también puede ejecutarse con una sola GPU en una máquina con 64 GB de RAM, a la mitad de velocidad de decodificación.

La release incluye el tokenizador (tekken.json) y el params.json originales, con 30.713 parámetros verificados sin diferencias frente al checkpoint de Mistral. No incluye la torre de visión; para eso existe un artefacto separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (28 capas MoE) con capas Gated DeltaProduct, capa MTP y atención con indexer |
| Parametros totales | 95.000 millones |
| Parametros activos | 7.000 millones |
| Longitud de contexto | Hasta 1.048.576 tokens (131.072 en el lanzador por defecto con `--tp 2`) |
| Tipos de cuantizacion | MXFP4 (expertos enrutados: E2M1 + escala UE8M0 cada 32 elementos), MXFP8 (atención, indexer query, experto compartido, FFN densa, proyecciones de entrada MTP), BF16/FP32 (resto de componentes) |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (other) |
| Formato de pesos | .ninfer (capy-flash), dos ficheros por artefacto; el modelo base está en consolidated.safetensors |

## Arquitectura y entrenamiento

Arquitectura híbrida con 28 capas MoE y 512 expertos enrutados por capa, además de una capa MTP (multi-token prediction) usada para decodificación especulativa con un vocabulario de 262.144 tokens. Incorpora capas Gated DeltaProduct, un indexer para atención de largo alcance, proyecciones latentes, router, embeddings de tokens y cabeza de salida. Los expertos enrutados conservan su cuantización MXFP4 original (códigos E2M1 con una escala UE8M0 por cada 32 elementos); las proyecciones que Mistral almacena en BF16 con `qscale_weight` se convierten a los mismos valores MXFP8 que su implementación calcula en carga, bit a bit. Las activaciones permanecen en 16 bits: los expertos operan con entradas BF16 y acumulación FP32, y los logits son FP32.

La conversión a formato ninfer se realizó con las herramientas de capy-flash v0.18.0 (Python 3.11, PyTorch y NumPy) en un Ryzen 9 9900X durante 164 segundos. La verificación comparó los 30.713 parámetros del artefacto con el checkpoint original con 0 diferencias. Para la decodificación especulativa se incluye una shortlist de 81.920 tokens (los de control, el prefijo de IDs hasta 40.960 y los 40.960 más frecuentes sobre The Pile, issues y parches de software, Wikipedia en italiano, Alpaca en italiano y chats de WildGuard); entre el 0,2 % y el 2,6 % de los tokens retenidos quedan fuera de la shortlist según el corpus, lo que solo afecta a los borradores, nunca al texto generado. No se han publicado datos sobre número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto con razonamiento, matemáticas y código.
- Decodificación especulativa mediante capa MTP con ventana de borradores sobre shortlist (de uno a tres borradores por ronda desde capy-flash v0.19.1).
- Contexto largo de hasta 1.048.576 tokens con caché KV en RAM.
- API compatible con OpenAI y Anthropic (endpoints en el puerto 8080).
- Servicio concurrente de hasta 8 peticiones.
- Capacidades multilingües: no disponibles en la información proporcionada (la shortlist de borradores incluye corpus en italiano e inglés, pero no se documentan los idiomas soportados por el modelo).
- Capacidad de visión no incluida en este artefacto: existe una variante separada con torre de visión (capy-flash v0.19.1 o superior).
- Tokenizador tekken y plantilla de chat v15 integrados.

## Casos de uso

- Servicio de chat local en dos GPUs de consumo: con dos RTX 5070 Ti de 16 GB se puede servir el modelo en tensor parallel con API compatible OpenAI, adecuado para equipos de desarrollo que quieran un 95B en hardware de escritorio.
- Análisis de documentos largos: la ventana de hasta 1.048.576 tokens con caché KV en RAM permite procesar repositorios completos, expedientes extensos o libros enteros sin truncado.
- Asistencia de código en pipelines CI/CD: la API compatible OpenAI facilita scripts automáticos de revisión de cambios y generación de parches.
- Resumen y extracción de información sobre corpus largos en italiano o inglés: la shortlist de borradores fue construida con corpus de Wikipedia y Alpaca en italiano, lo que sugiere buen comportamiento en esos idiomas.
- Prototipado de agentes multi-paso: el soporte de tool calling no está documentado explícitamente en esta ficha, por lo que debe validarse antes de usarlo; el formato de chat v15 integrado permite conversaciones estructuradas.
- Banco de pruebas de investigación sobre decodificación especulativa: la combinación MTP más shortlist hace del artefacto una base reproducible para estudiar latencia y tasa de aceptación de borradores.
- Despliegue con una única GPU en máquinas con 64 GB de RAM: útil cuando se prioriza ahorrar una tarjeta sobre la velocidad de decodificación (aprox. la mitad).
- Flujos offline o de baja concurrencia: hasta 8 peticiones simultáneas con estados en RAM de 4 GiB por conversación (1 GiB en modo una GPU).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Dos GPUs NVIDIA `sm_120` de 16 GB de VRAM (probado en dos RTX 5070 Ti; no requiere peer-to-peer).
- Con capy-flash v0.18.1 o superior, una sola GPU `sm_120` de 16 GB es suficiente en una máquina con 64 GB de RAM (decodificación a la mitad de velocidad).
- RAM del sistema: aproximadamente 60 GiB libres (los expertos enrutados ocupan una asignación page-locked de 46 GiB).
- CPU con AVX-512 (F/BW/VL, BF16) o AVX2 + FMA; un hilo por núcleo físico para el cómputo de expertos en CPU (configurable con `--expert-cpu-threads N`).
- Disco: 62 GB (artefacto de 58.648.719.104 bytes en dos ficheros).
- Controlador NVIDIA con soporte CUDA 13.1 (R580 o posterior).
- Linux x86_64 y capy-flash v0.18.0 o superior.
- Memoria de estado para conversaciones inactivas: 4 GiB + 8 estados en modo doble GPU; 1 GiB + 2 estados en modo una GPU (8 desde v0.20.0).
- Motor de despliegue: capy-flash exclusivamente (formato .ninfer); no hay conversión a GGUF, vLLM, TGI ni Ollama documentada.
- Latencia y throughput: no disponibles más allá de la indicación de que el modo una GPU decodifica aproximadamente a la mitad de velocidad que el modo dos GPUs.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Cuantizacion | Licencia | Hardware |
|---|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-capy-flash | 95B | 7B | Hasta 1.048.576 | MXFP4 + MXFP8 | mistral-5-ecosystem-open-weight-license | 2x 16 GB o 1x 16 GB + 64 GB RAM |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B | 7B | no disponible | BF16 con qscale_weight | mistral-5-ecosystem-open-weight-license | no disponible |
| Feyd89/NemoChonk-Nano-95B-A7B-Preview-Vision-capy-flash | 95B | 7B | no disponible | MXFP4 + MXFP8 | no disponible | capy-flash v0.19.1+ |

No se dispone de datos sobre modelos de terceros comparables en la información proporcionada.

## Limitaciones y advertencias

- Licencia `mistral-5-ecosystem-open-weight-license`: es una licencia "other", por lo que las condiciones de uso comercial deben revisarse en LICENSE.md antes de desplegar en producción.
- Requiere hardware específico: GPUs `sm_120` con CUDA 13.1 (R580 o posterior) y 60 GiB de RAM libre; no funciona en GPUs de generaciones anteriores.
- Dependencia exclusiva de capy-flash en versión concreta (v0.18.0 mínimo); el formato .ninfer no es portable a otros motores.
- La torre de visión no está incluida; el artefacto es solo de texto.
- La shortlist de borradores descarta entre el 0,2 % y el 2,6 % de los tokens según el corpus; esto no afecta al texto final, solo a la eficacia de la decodificación especulativa.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; aplican los habituales de los modelos base.
- Idiomas soportados no documentados formalmente; la evidencia indirecta indica buen comportamiento en italiano e inglés.
- Deficiencias de contexto: el lanzador por defecto limita el contexto a 131.072 tokens aunque el modelo admita hasta 1.048.576.
- Concurrencia limitada a 8 peticiones simultáneas en el lanzador.
- No se han publicado benchmarks que permitan verificar la calidad de la conversión frente a la release original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Feyd89/NemoChonk-Nano-95B-A7B-Preview-capy-flash
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Variante con visión: https://huggingface.co/Feyd89/NemoChonk-Nano-95B-A7B-Preview-Vision-capy-flash
- Repositorio capy-flash: https://github.com/ValerioDolci/capy-flash
- Script de instalación: https://raw.githubusercontent.com/ValerioDolci/capy-flash/main/install.sh

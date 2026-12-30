# kingjones777/Muse-Glimmer-30B-ROCmFPX-Q8_0-AGENT-GGUF

## Resumen

Muse-Glimmer-30B-ROCmFPX-Q8_0-AGENT-GGUF es una cuantización en 8 bits de tipo ROCmFPX del modelo multimodal Muse-Glimmer-30B (base `meta-models/Muse-Glimmer-30B`), publicada por el usuario kingjones777. No es un modelo entrenado desde cero, sino un artefacto de despliegue: un GGUF de 27,23 GiB (29.235.965.312 bytes) con 8,39 bits por peso efectivos, generado a partir de un GGUF BF16 de 55.725.514.112 bytes, no de una recuantización de un fichero más pequeño.

El modelo base es un transformer multimodal (pipeline `image-text-to-text`) de unos 27.854.794.240 parámetros según los metadatos del Hub, con un proyector de visión separado (`mmproj-muse-glimmer-30B-BF16.gguf`, 3,85 GB en BF16). La cuantización está específicamente orientada a AMD Strix Halo (Ryzen AI Max+ 395, Radeon 8060S, arquitectura gfx1151) y emplea tipos de tensor ROCmFP4/ROCmFPX que el llama.cpp oficial no reconoce.

Su relevancia es práctica: permite ejecutar un modelo de ~30B con visión y tool calling en memoria unificada de 128 GB, con decodificación especulativa mediante cabezal DFlash y una ventana de contexto cargada de 131.072 tokens. Requiere, sin embargo, un fork concreto de llama.cpp o el motor Super Roc, lo que limita su portabilidad fuera del ecosistema AMD descrito.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (arquitectura `muse-glimmer`, no soportada en upstream de llama.cpp); proyector de visión separado en BF16 |
| Parametros totales | 27.854.794.240 (metadatos del Hub) |
| Parametros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | 131.072 tokens cargados y medidos en la configuración de referencia |
| Tipos de cuantizacion | Q8_0 (8,5 bpw) y ROCmFPX 8-bit (8,25 bpw), ftype ggml 115 (`Q8_0_ROCMFPX_AGENT`); normas y escalas en FP32 |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Other (no especificada en detalle) |
| Formato de pesos | GGUF (librería `gguf`); fichero principal de 27,23 GiB más `mmproj-muse-glimmer-30B-BF16.gguf` de 3,85 GB |

## Arquitectura y entrenamiento

La ficha corresponde a un artefacto de cuantización, no a un entrenamiento. El modelo base, Muse-Glimmer-30B, se describe como una arquitectura multimodal denominada `muse-glimmer`, con una parte de texto y un proyector de visión. El autor del repositorio indica que esta arquitectura no existe en el llama.cpp upstream y que ejecutarla de extremo a extremo requiere tres piezas: el grafo de texto, el proyector de visión y el parser de chat, todas ellas incluidas en `patches/muse-glimmer-complete.patch` (20 ficheros, 81.968 bytes, con `git apply --check` limpio).

En cuanto a la cuantización, los pesos se reparten en dos bloques: capas feed-forward, atención, cabeza de salida y embedding de entrada en Q8_0 a 8,5 bits por peso (16,78 GB), y capas feed-forward y de atención en ROCmFPX de 8 bits a 8,25 bpw (12,44 GB), con normas y escalas en FP32 (6 MB). El modelo incorpora un modo de razonamiento permanente con niveles `low`, `medium`, `high` y `xhigh`, siendo `high` el valor por defecto del fabricante del modelo base. La decodificación especulativa se realiza con un cabezal DFlash, no con MTP. No hay información disponible sobre volumen de tokens de entrenamiento, composición del dataset ni uso de RLHF o DPO.

## Capacidades

- Generación de texto conversacional en inglés, con modo de razonamiento configurable en cuatro niveles (`low`, `medium`, `high`, `xhigh`).
- Comprensión de imágenes en modo `image-text-to-text` (verificada con una prueba de posicionamiento a 256x256, que requiere desactivar Flash Attention, `-fa off`).
- Tool calling y function calling: la medición registra 4/8 llamadas correctas en modo requerido y 0/8 en modo automático.
- Uso como agente en flujos de varios pasos, con caché de prompt operativa (4.864 de 4.896 tokens reutilizados en el segundo turno).
- Parser de chat que produce contenido limpio sin fuga de tokens de control.
- Generación de código, medida específicamente a 7,4 tokens/s de media en dos prompts de código.
- Soporte multilingüe limitado: la tarjeta solo declara inglés.

## Casos de uso

- Asistente local de programación: el modelo genera código a 7,4 tok/s y soporta tool calling en modo requerido (4/8), por lo que puede integrarse en un flujo de edición de ficheros y ejecución de comandos sobre una estación Strix Halo con 128 GB de memoria unificada.
- Automatización de agentes con contexto largo: la ventana cargada de 131.072 tokens y la caché de prompt (4.864/4.896 tokens reutilizados) permiten mantener conversaciones multi-turno con repositorios o documentos extensos sin recargar el contexto.
- Análisis de documentos con imágenes: al ser un modelo `image-text-to-text` con proyector de visión BF16, puede procesar capturas, diagramas o páginas escaneadas, siempre con `-fa off` y en un build que soporte visión.
- Servidor local compatible con API de OpenAI: la etiqueta `endpoints_compatible` y el arranque con `superroc serve --served-model-name muse-glimmer-30B-agent` permiten exponerlo en `127.0.0.1:8080` como alternativa local a APIs en la nube.
- Integración en el IDE mediante Lemonade: con `lemonade config set llamacpp.rocm_bin=/opt/superroc/lemonade` y `lemonade pull Muse-Glimmer-30B-ROCmFPX-Q8_0-AGENT` se puede usar en modo chat desde el cliente de Lemonade.
- Evaluación de inferencia en hardware AMD: el repositorio publica cifras reproducibles (254,8 tok/s de prompt a 1k, 271,8 tok/s a 8k, 6,76 tok/s de generación a 1k) que sirven como referencia para comparar configuraciones de gfx1151, gfx1100/1101/1102/1103, gfx1150/1152 y gfx1200/1201.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Las únicas métricas son de inferencia y corrección, medidas el 2026-11-24 en un Ryzen AI Max+ 395 con 128 GB y Super Roc 0.20.2, una petición cada vez:

| Metrica | Valor |
|---|---|
| Tiempo de carga | 37 s |
| Prompt tok/s (p1k) | 254,8 |
| Prompt tok/s (p8k) | 271,8 |
| Generacion tok/s (p1k) | 6,76 |
| Generacion tok/s (p8k) | 5,74 |
| Generacion de codigo tok/s | 7,4 |
| Decodificacion sin cabezal borrador | 7,22 tok/s (mediana de 3: 7,22 / 7,21 / 7,26) |
| Decodificacion con DFlash, prosa | 11,31 tok/s |
| Correccion (391 / Tokyo / 366) | 3/3 |
| Vision (256x256) | Pass, requiere `-fa off` |
| Tool calls (required / auto) | 4/8 / 0/8 |
| Cache de prompt turno 2 | 4.864 / 4.896 tokens |
| Contexto cargado | 131.072 tokens |
| Vision en el build medido | No soportada por ese build |
| Drafter | Desactivado |

## Requisitos de hardware

- VRAM/memoria: 27,23 GiB para el fichero principal más 3,85 GB del proyector de visión en BF16; el entorno de referencia usa 128 GB de memoria unificada en Ryzen AI Max+ 395.
- GPU de referencia: AMD Radeon 8060S (gfx1151) integrada en Strix Halo; tiempo de carga medido de 37 s.
- Otras GPU AMD en vista previa: RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201) mediante el build AMD Preview 1, sin velocidades publicadas.
- En GPU con menos memoria que el modelo, algunas capas pueden quedar en memoria de sistema a costa de velocidad.
- No cabe en GPU de consumo con 24 GB o menos en esta cuantización de 8 bits; no hay datos sobre cuantizaciones menores.
- Despliegue: Super Roc (`superroc serve ... --context 131072 -t 0 --presence-penalty 0 -p none`) o el fork `kingjones30/ROCmFPX` de llama.cpp compilado con `-DGGML_HIP=ON -DGPU_TARGETS=gfx1151`; el llama.cpp oficial no carga el fichero.
- Integración con Lemonade como cliente; compatibilidad con endpoints estilo OpenAI.
- Throughput y latencia: 254,8 tok/s de prompt a 1k, 6,76 tok/s de generación a 1k, 11,31 tok/s con DFlash en prosa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-30B-ROCmFPX-Q8_0-AGENT | 27.854.794.240 | 131.072 tokens | GGUF Q8_0 + ROCmFPX 8-bit | Other | Requiere fork de llama.cpp o Super Roc; visión con `-fa off` |
| Muse-Glimmer-30B (base, BF16 GGUF) | no disponible | no disponible | BF16 GGUF (55.725.514.112 bytes) | Other | Origen de la cuantización; mismo pipeline multimodal |
| ROCmFPX (formato, no modelo) | no aplica | no aplica | Tipos ROCmFP4 en llama.cpp | no disponible | Soporta los tipos de tensor, pero no la arquitectura `muse-glimmer` |

No se dispone de datos sobre otros modelos comparables de la misma categoría y tamaño en la información proporcionada.

## Limitaciones y advertencias

- Portabilidad muy restringida: el llama.cpp estándar no carga el fichero; hace falta el fork `kingjones30/ROCmFPX` o Super Roc, y el soporte de la arquitectura `muse-glimmer` depende de un parche aplicado manualmente.
- La visión no está soportada por el build medido y las pruebas realizadas requieren desactivar Flash Attention.
- Idiomas: solo inglés declarado, lo que descarta producción en castellano sin validación previa.
- Tool calling automático con resultado 0/8: el modo `auto` no es fiable; conviene forzar el modo requerido (4/8).
- Licencia "other" sin texto publicado en la información disponible: hay que verificar la licencia del modelo base `meta-models/Muse-Glimmer-30B` antes de cualquier uso comercial.
- Velocidad de generación baja en el hardware de referencia (6,76 tok/s a 1k, 5,74 tok/s a 8k), insuficiente para casos de uso interactivos de alto volumen.
- Sin cifras publicadas para GPU AMD distintas de gfx1151; los resultados en RDNA 3, 3.5 y 4 son de vista previa y no están verificados.
- Riesgo de alucinación inherente a modelos de lenguaje sin evaluación publicada de benchmarks; la única verificaci��n de corrección es de 3/3 en tres preguntas (391, Tokyo, 366).
- Hugging Face no reconoce los tipos de tensor ROCmFPX, por lo que la etiqueta de tamaño del repositorio puede no coincidir con el contenido real del fichero.
- El modo de razonamiento está siempre activo y solo se controla por nivel, sin opción de desactivarlo por completo.

## Enlaces

- Hugging Face: https://huggingface.co/kingjones777/Muse-Glimmer-30B-ROCmFPX-Q8_0-AGENT-GGUF
- Modelo base: `meta-models/Muse-Glimmer-30B` (referenciado en los metadatos del repositorio)
- Fork de llama.cpp: https://github.com/kingjones30/ROCmFPX
- ROCmFPX upstream: https://github.com/charlie12345/ROCmFPX
- Motor Super Roc: https://github.com/kingjones30/superroc
- Build AMD Preview 1: https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Documentación de Lemonade: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
- Issues de Super Roc: https://github.com/kingjones30/superroc/issues/4

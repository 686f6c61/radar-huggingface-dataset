# kingjones777/Ornith-1.5-9B-ROCmFP4-COHERENT-GGUF

## Resumen

Ornith-1.5-9B-ROCmFP4-COHERENT-GGUF es una cuantización de 4 bits del modelo multimodal Ornith-1.5-9B (desarrollado por ornith-ai), publicada por el usuario kingjones777 y orientada específicamente a GPUs AMD Strix Halo (gfx1151, Ryzen AI Max+ 395). Emplea el formato propietario `Q4_0_ROCMFP4_COHERENT` (ftype 102), que introduce tipos de tensor FP4/FP8 nativos de AMD mediante el fork ROCmFPX de llama.cpp, ausentes en el llama.cpp principal.

El modelo resuelve el problema de ejecutar un modelo multimodal de ~9.000 millones de parámetros en memoria unificada de un APU AMD con calidad razonable: el archivo GGUF pesa 5,19 GiB con 4,98 bits por peso (BPW), preservando embeddings y cabeza de salida en Q6_K. Incluye un proyector de visión (`mmproj-Ornith-1.5-9B-BF16.gguf`) y soporta una ventana de contexto de 131.072 tokens.

Su relevancia radica en que es una de las pocas cuantizaciones publicadas para el ecosistema ROCmFPX en Strix Halo, con métricas medidas (36,27 tok/s de decodificación, 1.206,6 tok/s de prompt processing) y verificación byte a byte del origen BF16. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base multimodal image-text-to-text; `tie_word_embeddings: false`) |
| Parametros totales | 8.953.803.264 (~8,95 B) |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | `Q4_0_ROCMFP4_COHERENT` (ftype 102, 4,98 BPW); variantes en el repo: FAST_COHERENT (ftype 104), STRIX_LEAN (ftype 106), ftypes 114/111/115 en Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (más `mmproj` GGUF para visión) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base Ornith-1.5-9B en la documentación proporcionada: no se especifica si es un transformer denso, MoE o híbrido, ni el número de tokens de entrenamiento, composición del dataset o técnicas de alineación (RLHF/DPO). El pipeline declarado es `image-text-to-text`, lo que confirma capacidad multimodal de entrada imagen y texto.

La contribución técnica destacable es la cuantización: se parte del BF16 GGUF oficial de ornith-ai (17.920.696.768 bytes, verificado byte a byte) y se convierte a tipos de tensor FP4/FP8 nativos de AMD mediante ROCmFPX. El proceso protege explícitamente `token_embd.weight` y `output.weight` en Q6_K (verificado con un parser independiente tras la cuantización), algo que los ftypes por defecto no garantizan. El modelo declara `mtp_num_hidden_layers: 1` en `config.json`, pero los safetensors publicados no contienen pesos MTP y el GGUF no tiene la clave `nextn_predict_layers`, por lo que la decodificación especulativa no está disponible.

## Capacidades

- Generación de texto conversacional multi-turno (`conversational`).
- Comprensión de imagen y texto (pipeline `image-text-to-text`), con proyector de visión incluido; la prueba de visión reportada es "pass".
- Modo de razonamiento ("thinking") controlable por petición mediante `chat_template_kwargs.enable_thinking`; en el comando de ejemplo se desactiva con `--think off`.
- Soporte de tool calling / function calling: se reportan 7/8 llamadas correctas en modo required y 7/8 en modo auto.
- Caché de prompt: 6.962 de 6.986 tokens reutilizados en el segundo turno.
- Capacidades multilingües: no disponibles.
- No se documentan capacidades de audio ni de agente autónomo multi-paso más allá del tool calling.

## Casos de uso

- Asistente local multimodal en Strix Halo: el modelo puede procesar imágenes junto con texto en un APU de 128 GB de memoria unificada, adecuado para consultas sobre capturas, documentos escaneados o fotografías sin depender de la nube.
- Atención al cliente automatizada: con 131.072 tokens de contexto y soporte conversacional, puede mantener hilos largos de conversación con historial extenso y caché de prompt que evita reprocesar el prefijo.
- Automatización de herramientas en local: el soporte de tool calling (7/8 en pruebas) permite integrarlo en flujos donde el modelo decide invocar funciones locales, con la ventaja de no enviar datos a terceros.
- Generación de código asistida: se midieron 40,4 tok/s en dos prompts de código; útil para autocompletado o generación de fragmentos en un entorno de desarrollo local.
- Análisis de documentos con imágenes: extracción de información de facturas, formularios o diagramas combinando el proyector de visión con contexto largo.
- Prototipado e investigación sobre cuantización FP4 en AMD: el repositorio sirve como referencia reproducible para evaluar ROCmFPX y comparar ftypes (COHERENT, FAST, LEAN, Q8_0) en gfx1151.
- Despliegue con Lemonade: la integración documentada (`lemonade pull` / `lemonade chat`) permite servir el modelo como endpoint compatible en una estación de trabajo AMD.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Sí se publican métricas de rendimiento de inferencia medidas en Ryzen AI Max+ 395 (gfx1151), 128 GB, ROCm 7.13.0, Super Roc 0.20.0:

| Metrica | Valor |
|---|---|
| Tiempo de carga | 8 s |
| Prompt tok/s (p1k) | 1206,6 |
| Prompt tok/s (p8k) | 1231,5 |
| Generacion tok/s (p1k) | 40,11 |
| Generacion tok/s (p8k) | 37,21 |
| Generacion de codigo tok/s | 40,4 (media de 2 prompts) |
| Tool calls (required / auto) | 7/8 / 7/8 |
| Caché de prompt turno 2 | 6962 / 6986 tokens |
| Contexto cargado | 131072 tokens |
| Vision | pass |
| Drafter | off |

Medición de decodificación del ftype 102 (mediana de 5 ejecuciones, 2 warm-ups descartados, 300 tokens): 36,27 tok/s (rango 35,13–36,47). Tamaño del archivo: 5,19 GiB, 4,98 BPW. Proyector de visión: 921.704.416 bytes.

## Requisitos de hardware

- VRAM/memoria: 5,19 GiB para el GGUF principal más ~0,92 GB del proyector de visión; en Strix Halo se usa memoria unificada de 128 GB.
- GPU objetivo: AMD Ryzen AI Max+ 395 (Strix Halo, gfx1151) con ROCm 7.13.0.
- Otras GPUs AMD en vista previa: RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), otras RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201) mediante el build "AMD Preview 1" de Super Roc; sin velocidades publicadas. Si la GPU tiene menos memoria que el modelo, algunas capas quedan en memoria del sistema a menor velocidad.
- No es compatible con llama.cpp principal, Ollama ni LM Studio: los tipos `Q4_0_ROCMFP4_*` y `Q*_0_ROCMFPX*` no existen en mainline. Requiere un build de llama.cpp con soporte ROCmFPX o el motor Super Roc.
- Despliegue: Super Roc (`superroc serve ...`), Lemonade (`lemonade pull` / `lemonade chat`), o builds ROCmFPX de llama.cpp.
- Latencia y throughput: 40,11 tok/s de generación a p1k y 37,21 a p8k; 1.206,6–1.231,5 tok/s de prompt processing; una petición a la vez.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de calidad del modelo base ni de cuantizaciones comparables en la información proporcionada. Las alternativas dentro del mismo repositorio son:

| Variante | ftype | Tamano | BPW | token_embd | output.weight | Decode |
|---|---|---|---|---|---|---|
| COHERENT | 102 | 5,19 GiB | 4,98 | Q6_K | Q6_K | 36,27 t/s |
| FAST_COHERENT | 104 | no disponible | no disponible | Q6_K | Q6_K | no disponible |
| STRIX_LEAN | 106 | no disponible | no disponible | Q5_K | Q6_K | no disponible |
| Q8_0 (114/111/115) | 114/111/115 | no disponible | no disponible | Q8_0 | Q8_0 | no disponible |

Comparación con modelos de otros autores: no disponible.

## Limitaciones y advertencias

- Incompatibilidad con herramientas estándar: no carga en llama.cpp principal, Ollama ni LM Studio; requiere ROCmFPX o Super Roc. Esto limita la portabilidad y el soporte comunitario.
- Decodificación especulativa no disponible: el `config.json` declara `mtp_num_hidden_layers: 1`, pero no hay pesos MTP en los safetensors ni clave `nextn_predict_layers` en el GGUF, y no se publica drafter.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinación: no cuantificado en la documentación; al ser un modelo de 9B en 4 bits, cabe esperar degradación frente al BF16 original, aunque no se aportan mediciones.
- Idiomas soportados: no disponibles; no se garantiza cobertura multilingüe.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base es de ornith-ai y conviene verificar sus términos adicionales si los hubiera (no documentados aquí).
- Protección de cabeza: el ftype 106 (STRIX_LEAN) no protege `output.weight` en Q6_K por defecto; hay que solicitarlo y verificarlo. El ftype 102 sí lo hace.
- Rendimiento medido en una única configuración (Ryzen AI Max+ 395, 128 GB, Super Roc 0.20.0, una petición a la vez); no hay datos para otras GPUs.
- El repositorio tiene 669 descargas y 0 likes; el soporte y mantenimiento dependen de un único autor.

## Enlaces

- Hugging Face: https://huggingface.co/kingjones777/Ornith-1.5-9B-ROCmFP4-COHERENT-GGUF
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B
- GGUF base: https://huggingface.co/ornith-ai/Ornith-1.5-9B-GGUF
- ROCmFPX (fork de llama.cpp): https://github.com/charlie12345/ROCmFPX
- Super Roc (motor de inferencia): https://github.com/kingjones30/superroc
- Release AMD Preview 1: https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Issue de reportes para otras GPUs AMD: https://github.com/kingjones30/superroc/issues/4
- Documentación de Lemonade: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md

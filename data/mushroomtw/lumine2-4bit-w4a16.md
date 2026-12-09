# MushroomTW/Lumine2-4bit-W4A16

## Resumen

Lumine2-4bit-W4A16 es una cuantización de 4 bits del checkpoint LumineResearch/Lumine2, un modelo multimodal de tipo image-text-to-text especializado en actuar como agente de videojuegos mediante control real de teclado y ratón a nivel de sistema operativo. Lo publica el usuario MushroomTW sobre el modelo base de LumineResearch, y la cuantización la realiza la herramienta de sho0501 (Lumine2-sm80-4bit) con el preset ultra-light.

El modelo conserva la arquitectura del original (tag qwen3_5, con capas Gated DeltaNet y una cabeza MTP) y reduce el peso de los pesos lineales del LLM a INT4 simétrico GPTQ con grupo de 128, manteniendo el codificador visual, lm_head y embed_tokens en INT8 por canal, y algunas partes sensibles (cabeza MTP, compuertas Gated DeltaNet, normas) en BF16. El resultado ocupa 6,1 GB en disco (3,32 GB W4A16 + 2,32 GB INT8 + 0,48 GB BF16) y suma 10.670.223.088 parámetros totales.

Es relevante porque permite ejecutar un agente de juego multimodal en una GPU consumer o en una NVIDIA L4 de Colab, algo inviable con el checkpoint BF16 original, a cambio de una pérdida de precisión aún no medida. El modelo piensa habitualmente en chino; existe una variante equivalente en inglés (sho0501/Lumine2-EN-4bit-W4A16). La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (tag qwen3_5) con capas Gated DeltaNet y cabeza MTP; codificador visual + LLM |
| Parametros totales | 10.670.223.088 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | LLM lineal: GPTQ simetrico INT4, group size 128 (W4A16); vision encoder, lm_head y embed_tokens: INT8 por canal (W8A16); MTP head, compuertas Gated DeltaNet (in_proj_a/b, conv1d, A_log, dt_bias) y normas: BF16 |
| Idiomas soportados | zh, en (el modelo tiende a razonar en chino) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors; kernels Marlin INT4 para SM80/SM86/SM89) |

## Arquitectura y entrenamiento

El checkpoint es una cuantización, no un reentrenamiento. Parte de LumineResearch/Lumine2 en el commit 64536d015fde3c5b519b05b314ada4c64beb646f, el mismo checkpoint usado en el informe técnico de Lumine 2. La arquitectura subyacente es un modelo multimodal image-text-to-text identificado con el tag qwen3_5, que combina un codificador visual con un LLM que incorpora capas Gated DeltaNet y una cabeza MTP (multi-token prediction). No se dispone de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en la información proporcionada.

La cuantización se realizó con llm-compressor mediante el script colab/quantize_lumine2_w4a16.py --preset ultra-light del repositorio sho0501/Lumine2-sm80-4bit (commit bf7e7e4). Se calibró con 128 muestras construidas por el cuantizador a partir de LumineResearch/Lumine2-data. Las capas lineales del LLM pasan a GPTQ INT4 simétrico con grupo de 128; el codificador visual, lm_head y embed_tokens se mantienen en INT8 por canal; y la cabeza MTP, las compuertas Gated DeltaNet y las normas se conservan en BF16 para preservar estabilidad. El proceso completo se ejecutó en una Google Colab L4 en unos 25 minutos. Las comprobaciones del cuantizador (recuento de tensores, 200 módulos INT4, presencia de pesos MTP y de visión, IDs de tokens especiales y forward pass de prueba) pasaron.

## Capacidades

- Generación de acciones de juego estructuradas: emite acciones bien formadas entre las etiquetas action_start y action_end, pensadas para controlar teclado y ratón a nivel de sistema operativo.
- Comprensión de imágenes: pipeline image-text-to-text, con codificador visual conservado en INT8.
- Razonamiento multimodal multi-paso orientado a agentes (game-agent), con planificación de acciones a partir de fotogramas.
- Razonamiento interno en chino por defecto; existe una variante en inglés publicada por separado.
- Conversación multi-turno (tag conversational).
- Idiomas: chino e inglés.
- No se documenta soporte explícito de tool calling ni function calling en la información disponible.
- No se documentan capacidades de audio.

## Casos de uso

- Agentes de videojuego automatizados: el modelo recibe fotogramas y emite secuencias de teclado y ratón; su tamaño cuantizado (6,1 GB) permite ejecutarlo en una L4 o en GPU consumer para prototipar agentes que juegan en entornos controlados.
- Investigación en agentes visuales: sirve como checkpoint ligero para reproducir experimentos del informe técnico de Lumine 2 sin necesidad de hardware de gama alta, aceptando la pérdida de precisión no medida.
- Pruebas de automatización de interfaz gráfica: al enviar input real de teclado y ratón, puede emplearse en máquinas virtuales dedicadas para validar flujos de UI de forma autónoma.
- Benchmarking de cuantización: útil para comparar el comportamiento INT4 W4A16 frente al BF16 original en tareas de control de juego, midiendo latencia y tasa de acciones válidas.
- Despliegue de bajo coste en entornos con GPUs SM80/SM86/SM89: los kernels Marlin INT4 del servidor fork permiten servir el modelo en GPUs Ampere y Ada sin recurrir a A100/H100.
- Evaluación de agentes en chino: al razonar por defecto en chino, encaja en estudios sobre planificación de agentes en ese idioma, con la variante EN disponible para comparaciones cross-lingüe.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precisión (MMLU, HumanEval, GSM8K u otros) en la información disponible. El autor indica explícitamente que no se ha ejecutado ninguna comparación de accuracy frente al BF16.

Los únicos datos de rendimiento disponibles son de latencia en el servidor fork:

| Escenario | Hardware | Latencia |
|---|---|---|
| Lumine2-4bit-W4A16, frames sintéticos, incluyendo ida y vuelta de red | NVIDIA L4 | ~315 ms por paso |
| Lumine2-EN-4bit-W4A16 (mismo preset), Minecraft | NVIDIA L4 | ~300 ms de tiempo de servidor por paso (mediana) |

## Requisitos de hardware

- VRAM estimada: el repo pesa 6,1 GB en disco (3,32 GB W4A16 + 2,32 GB INT8 + 0,48 GB BF16); la VRAM necesaria para inferencia será algo superior por activaciones y buffers, pero no se especifica una cifra exacta.
- GPU validadas: NVIDIA L4 (SM89) en Google Colab, con carga y respuesta correcta. Los kernels Marlin INT4 cubren SM80, SM86 y SM89 (Ampere y Ada).
- GPU consumer: sí cabe en GPUs consumer con suficiente VRAM (por ejemplo, RTX 30/40 series con 8 GB o más), siempre que sean SM80/SM86/SM89; no se ha validado en otras arquitecturas.
- Despliegue: no carga en el servidor oficial SASH, ni en vLLM, ni en llama.cpp. Es obligatorio usar el servidor fork sho0501/Lumine2-sm80-4bit (start_linux.sh), que habla el mismo protocolo que el servidor oficial y es compatible con el cliente Windows oficial.
- Latencia: ~315 ms por paso en L4 con frames sintéticos, incluyendo round trip de red; ~300 ms de servidor por paso en Minecraft con la variante EN.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Despliegue |
|---|---|---|---|---|---|
| Lumine2-4bit-W4A16 (este) | 10.670.223.088 | no disponible | W4A16 + INT8 + BF16 | Apache 2.0 | Servidor fork sho0501 (Marlin SM80/86/89) |
| LumineResearch/Lumine2 (BF16) | no disponible | no disponible | BF16 | Apache 2.0 | Servidor oficial SASH |
| sho0501/Lumine2-EN-4bit-W4A16 | no disponible | no disponible | W4A16 (mismo preset) | Apache 2.0 | Servidor fork sho0501 |

No se dispone de datos de rendimiento comparativos entre estas variantes; el autor solo reporta latencias y ninguna métrica de precisión.

## Limitaciones y advertencias

- Estado de validación ligero: solo se ha probado con frames sintéticos; no se ha evaluado en partidas reales ni se ha comparado su precisión con el BF16.
- Sin métricas de tarea: el cuantizador no reporta ninguna métrica de calidad, por lo que se desconoce la degradación real frente al modelo original.
- Compatibilidad restringida: no funciona en el servidor oficial, vLLM ni llama.cpp; requiere el fork sho0501 y GPUs SM80/SM86/SM89.
- Idioma: el modelo tiende a razonar en chino; para razonamiento en inglés hay que usar la variante EN publicada por sho0501.
- Riesgo de alucinación y de acciones erróneas: al emitir input real de teclado y ratón a nivel de sistema operativo, una acción incorrecta puede afectar al sistema anfitrión.
- Advertencia de seguridad del autor: ejecutar en una máquina dedicada o VM, con supervisión, y no usarlo para hacer trampas en juegos en línea.
- Licencia Apache 2.0: permite uso comercial, pero se heredan las obligaciones de atribución del modelo base.
- Sin datos sobre sesgos conocidos ni sobre longitud de contexto en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MushroomTW/Lumine2-4bit-W4A16
- Modelo base: https://huggingface.co/LumineResearch/Lumine2
- Dataset de calibración: https://huggingface.co/LumineResearch/Lumine2-data
- Variante en inglés: https://huggingface.co/sho0501/Lumine2-EN-4bit-W4A16
- Repositorio del cuantizador y servidor fork: https://github.com/sho0501/Lumine2-sm80-4bit

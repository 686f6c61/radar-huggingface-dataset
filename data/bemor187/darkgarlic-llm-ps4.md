# bemor187/darkgarlic-llm-ps4

## Resumen

DarkGarlic LLM es una aplicación homebrew para PlayStation 4 que ejecuta un modelo de lenguaje de 9.000 millones de parámetros directamente en la GPU de la consola, sin conexión a internet. Está desarrollado por el usuario bemor187 y se apoya en el motor Garlic LLM de Leonardo Alegría, que implementa los kernels de GPU y el formato de paquete. El modelo que empaqueta es una conversión del checkpoint abliterated de Qwen3.5-9B publicado por huihui-ai, es decir, los pesos originales de Qwen/Qwen3.5-9B con la dirección de rechazo eliminada mediante técnicas de abliteration.

El proyecto resuelve un problema muy concreto: llevar inferencia de un LLM de tamaño medio a hardware de consumo antiguo (PS4, PS4 Slim y PS4 Pro con GoldHEN) sin necesidad de servidores externos ni de copiar archivos adicionales. Todo el sistema (modelo de chat, cabeza de predicción multi-token, dictado por voz y síntesis de voz) va dentro de un único paquete PKG de 5,66 GB. La arquitectura subyacente es la del Qwen3.5-9B original, un transformer denso de 9.000 millones de parámetros, con un contexto operativo limitado a 16.000 tokens en la consola.

La relevancia actual es doble: por un lado demuestra que es viable ejecutar modelos de 9B cuantizados en GPUs integradas de consolas de 2013 mediante kernels personalizados; por otro, expone una API compatible con OpenAI en el puerto 8080 de la consola, lo que permite integrar el modelo en flujos de desarrollo locales. La licencia es mixta y requiere revisión antes de cualquier uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3.5-9B) con cabeza de predicción multi-token (MTP) |
| Parámetros totales | 9.000 millones (modelo base) |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 16.000 tokens en consola |
| Tipos de cuantización | Mixta 4-bit y 3-bit (matrices MLP grandes en 3-bit), más cabeza MTP |
| Idiomas soportados | Inglés, español, portugués, ruso (según tags); el modelo base Qwen3.5-9B soporta más idiomas |
| Licencia | Mixta (other / mixed), con enlace a LICENSE en el repositorio GitHub del autor |
| Formato de pesos | Binario propietario del motor Garlic LLM (`.bin`), empaquetado en PKG de PS4 |

## Arquitectura y entrenamiento

El modelo es una conversión directa de huihui-ai/Huihui-Qwen3.5-9B-abliterated, que a su vez deriva de Qwen/Qwen3.5-9B. La arquitectura es la del transformer denso de Qwen3.5 con 9.000 millones de parámetros. La innovación principal del paquete no está en el entrenamiento sino en la inferencia: el motor Garlic LLM implementa kernels de GPU para PS4 y un esquema de cuantización mixta en el que la mayoría de matrices usan 4 bits y las dos matrices MLP grandes de cada capa usan 3 bits, reduciendo el peso del modelo a 4,64 GB. Se añade una cabeza de predicción multi-token (MTP) de 212 MB que actúa como modelo borrador para decodificación especulativa: propone tokens que el modelo principal verifica, acelerando la generación.

No se dispone de información sobre el dataset de entrenamiento, el número de tokens, ni sobre si hubo RLHF o DPO en el modelo base. La técnica de abliteration aplicada por huihui-ai elimina la dirección de rechazo de los pesos, lo que altera el comportamiento del modelo respecto al original en materia de negativas a ciertas peticiones. El paquete incluye además dos modelos auxiliares: Parakeet TDT 0.6B v3 para reconocimiento de voz (25 idiomas europeos) y Chatterbox para síntesis de voz en español, inglés, portugués, ruso, italiano, francés y alemán.

## Capacidades

- Generación de texto conversacional multi-turno con contexto de hasta 16.000 tokens.
- Razonamiento y respuesta a instrucciones, heredado de Qwen3.5-9B.
- Generación de código, con velocidades reportadas de hasta 43 tokens/s en código.
- Capacidades multilingües en inglés, español, portugués y ruso (según los tags del modelo); el modelo base Qwen3.5-9B soporta un conjunto más amplio de idiomas.
- Dictado por voz mediante Parakeet TDT 0.6B v3 (25 idiomas europeos).
- Síntesis de voz mediante Chatterbox en siete idiomas.
- Servidor HTTP compatible con la API de OpenAI (`/v1/chat/completions`, `/health`) en el puerto 8080, activable con el botón L3.
- Autenticación opcional por Bearer token mediante el archivo `/data/garlic_api_key.txt`.
- Decodificación especulativa mediante cabeza MTP para acelerar la generación.
- Modo de razonamiento desactivado en la API (el razonamiento está apagado cuando se usa el endpoint).

## Casos de uso

- Asistente conversacional offline en la propia consola: el usuario interactúa con el modelo desde la pantalla de chat de PS4 sin conexión a internet, usando el teclado en pantalla o el dictado por voz con Parakeet. Adecuado para entornos sin red o con requisitos de privacidad.
- Servidor local de inferencia para desarrollo: activando la API con L3, la consola expone un endpoint compatible con OpenAI en la red local, lo que permite apuntar herramientas de desarrollo, scripts de prueba o clientes compatibles con OpenAI a `http://192.168.x.x:8080` sin coste de cloud.
- Generación de código en local: con velocidades de hasta 43 tokens/s en código, el modelo puede usarse para autocompletar fragmentos, generar funciones o explicar código desde un cliente conectado a la API de la consola.
- Dictado y transcripción de voz: el paquete integra Parakeet TDT 0.6B v3 para convertir voz en texto en 25 idiomas europeos, útil para transcribir notas o alimentar el chat por voz.
- Síntesis de voz para respuestas: Chatterbox permite que el modelo responda hablando en español, inglés, portugués, ruso, italiano, francés o alemán, lo que habilita interfaces conversacionales por voz completamente offline.
- Laboratorio de investigación sobre abliteration: al ejecutar un checkpoint abliterated en hardware de consumo, permite estudiar el comportamiento del modelo sin la dirección de rechazo en un entorno controlado y aislado de la red.
- Demostración educativa de inferencia en GPU integrada: sirve para ilustrar técnicas de cuantización mixta, decodificación especulativa y kernels personalizados en hardware con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor proporciona únicamente métricas de velocidad de inferencia del build original de Garlic LLM, no del checkpoint abliterated:

| Métrica | Valor reportado | Contexto |
|---|---|---|
| Velocidad en chat | 31–39 tokens/s | PS4 base o Slim, build original de Garlic LLM |
| Velocidad en código | hasta 43 tokens/s | PS4 base o Slim, build original de Garlic LLM |
| Carga en frío | ~45 segundos | PS4 base (CUH-1001A), firmware 13.52, GoldHEN 2.4b18.13, conversión abliterated |

El autor indica que la disposición del archivo es la misma que en el build original, por lo que la velocidad del checkpoint abliterated debería situarse en ese rango, pero no aporta una medición separada.

## Requisitos de hardware

- Hardware objetivo: PlayStation 4, PS4 Slim o PS4 Pro con GoldHEN instalado. Probado en firmwares 9.00, 9.04, 11.00, 11.52, 12.02, 12.50, 13.52 y 14.00.
- VRAM: no aplica en el sentido convencional; el modelo se ejecuta en la GPU de la consola con 4,64 GB de pesos del modelo de chat más 212 MB de la cabeza MTP y los modelos de voz (unos 763 MB adicionales).
- Almacenamiento: se necesita una unidad USB en formato exFAT (FAT32 no admite el archivo de 5,66 GB) y aproximadamente 10 GB libres si la consola copia el paquete al disco interno.
- GPU recomendadas: la GPU integrada de la PS4 (y variantes Slim y Pro). No se mencionan GPUs de PC.
- Cabe en GPU de consumo: sí, en la GPU de la PS4; no se proporcionan datos para GPUs de PC.
- Opciones de despliegue: paquete PKG instalado mediante el Package Installer de GoldHEN; API HTTP compatible con OpenAI en el puerto 8080. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 31–39 tokens/s en chat y hasta 43 tokens/s en código (build original); carga en frío de ~45 segundos. Una sola petición simultánea en la API.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| DarkGarlic LLM (este) | 9B | 16K en consola | Mixta (other) | PKG para PS4 con GoldHEN | Abliterated, cuantización mixta 4/3-bit, API OpenAI local |
| Qwen/Qwen3.5-9B | 9B | No disponible en la información | No disponible en la información | Hugging Face | Modelo base original, sin abliteration |
| huihui-ai/Huihui-Qwen3.5-9B-abliterated | 9B | No disponible en la información | No disponible en la información | Hugging Face | Checkpoint abliterated del que deriva DarkGarlic |
| Garlic LLM (build original) | 9B | 16K en consola | No disponible en la información | PKG para PS4 | Mismo motor, pesos Qwen3.5-9B sin abliteration |

No se dispone de datos de benchmarks para establecer una comparación de rendimiento entre estos modelos.

## Limitaciones y advertencias

- La abliteration elimina la dirección de rechazo de los pesos, lo que puede hacer que el modelo responda a peticiones que el modelo original rechazaría. Esto traslada la responsabilidad de filtrado al desarrollador o al usuario.
- Riesgo de alucinación inherente a los modelos de 9B, especialmente en tareas de razonamiento complejo o datos factuales.
- Contexto limitado a 16.000 tokens en la consola, inferior al contexto nativo del modelo base.
- La API procesa una sola petición a la vez, lo que limita su uso en producción con concurrencia.
- El modo de razonamiento está desactivado en la API.
- La licencia es mixta y remite a un archivo LICENSE en GitHub; es necesario revisarla antes de cualquier uso comercial o redistribución.
- Requiere GoldHEN y una consola con firmware compatible; el paquete no contiene exploit alguno.
- El formato de pesos es propietario del motor Garlic LLM, no safetensors ni GGUF, lo que dificulta su reutilización fuera de la consola.
- No se han publicado benchmarks de calidad del checkpoint abliterated; las únicas métricas son de velocidad.
- El proyecto tiene 0 descargas en el momento de la consulta, lo que sugiere poca validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bemor187/darkgarlic-llm-ps4
- Paquete de descarga: https://huggingface.co/bemor187/darkgarlic-llm-ps4/resolve/main/DarkGarlic-LLM-1.20-full.pkg
- Repositorio del autor (rama darkgarlic): https://github.com/bemor187/garlic-llm/tree/darkgarlic
- Licencia: https://github.com/bemor187/garlic-llm/blob/darkgarlic/LICENSE
- Motor Garlic LLM de Leonardo Alegría: https://github.com/leonardo-alegria/garlic-llm
- Issue upstream sobre carga en frío: https://github.com/leonardo-alegria/garlic-llm/issues/9
- Checkpoint abliterated base: https://huggingface.co/huihui-ai/Huihui-Qwen3.5-9B-abliterated
- Modelo base original: https://huggingface.co/Qwen/Qwen3.5-9B

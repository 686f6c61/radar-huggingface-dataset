# ahoybrotherbear/MiniCPM-o-5_5-MLX-4bit

## Resumen

MiniCPM-o 5.5 en cuantizacion MLX de 4 bits es una conversion para Apple Silicon del modelo omni openbmb/MiniCPM-o-5_5, un modelo any-to-any (texto, imagen, audio) de arquitectura mixta de expertos con 35.000 millones de parametros totales y 3.000 millones activos. La conversion la firma el usuario ahoybrotherbear y se apoya en la libreria mlx-vlm, con un fork especifico que anade soporte para este modelo y para conversacion en directo.

El modelo resuelve el problema de ejecutar un modelo multimodal moe grande (vision, oido y voz, con salida de habla) localmente en Macs con Apple Silicon, sin GPU de NVIDIA ni servicios en la nube. Es relevante porque ofrece capacidades de llamada en directo: escucha mientras habla, admite interrupciones, ve camara o pantalla a un fotograma por segundo y puede usar herramientas durante la conversacion. Requiere aproximadamente 27 GB de memoria en una llamada larga, segun el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer mixto de expertos (MoE) con atencion lineal, vision, audio y decodificador de voz causal (causal vocoder) |
| Parametros totales | 35 000 millones (35B) |
| Parametros activos | 3 000 millones (3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX 4 bits (grupo 64) para expertos, atencion y expertos compartidos; 8 bits (grupo 64) para routers, atencion lineal, embeddings y cabeza de salida; 16 bits para vision, audicion y habla |
| Idiomas soportados | ingles y chino (en, zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), 23,1 GB en disco |

## Arquitectura y entrenamiento

El modelo base es un MoE de 35B con 3B activos que integra codificadores de vision y audio y un decodificador de habla causal (causal HIFT) para generar voz y clonar una referencia de voz corta. La cuantizacion realizada mantiene en 8 bits componentes que mlx-vlm normalmente conserva en 16 bits (atencion lineal, embeddings y cabeza de salida), ahorrando aproximadamente 2 GB, y deja en 16 bits los modulos de vision, audicion y habla para preservar fidelidad multimodal.

El autor indica que no se ejecuto ningun benchmark sobre esta cuantizacion; solo pruebas manuales en un M3 Ultra con preguntas de texto, imagenes con un letrero, preguntas habladas, dos grabaciones con imagen y una respuesta hablada transcrita a continuacion. No hay informacion disponible sobre numero de tokens de entrenamiento, composicion del dataset ni etapas de RLHF o DPO en la documentacion proporcionada.

## Capacidades

- Entrada any-to-any: texto, imagen y audio; salida de texto y de voz.
- Generacion de habla con decodificador causal y clonacion de voz a partir de una grabacion corta (solo voces con permiso de uso).
- Conversacion en directo: el modelo escucha mientras habla, admite interrupciones y procesa un fotograma por segundo de camara o pantalla.
- Uso de herramientas durante la llamada: el autor añade funciones con descripcion en formato OpenAI; incluye de serie una herramienta de reloj.
- Memoria conversacional: mantiene lo dicho y aproximadamente los ultimos 90 segundos de camara o 30 segundos de pantalla.
- Segmentacion de tareas de vision y audio en modo de un turno mediante mlx_vlm.generate (imagen o audio con prompt de texto).
- Idiomas: ingles y chino.

## Casos de uso

- Asistente conversacional local en Mac: llamadas de varios minutos en tiempo real con entrada de voz, camara y pantalla, sin enviar datos fuera del equipo; el autor reporta tiempos de unos 0,2 s por segundo de escucha con camara y 0,4 s con pantalla en un M3 Ultra.
- Transcripcion y respuesta hablada en un unico turno: pasar una grabacion en WAV con mlx_vlm.generate y obtener texto o audio de respuesta, util en flujos de transcripcion o soporte sin microfono en directo.
- Lectura asistida de pantalla: el modelo describe imagenes o pantallas; para lectura literal de textos largos conviene conectar una herramienta de OCR, segun el autor, que con una herramienta leyo un articulo completo en voz alta.
- Clonacion de voz para demos y prototipado: generar respuestas habladas con una voz de referencia en WAV, util para pruebas de un asistente con marca de voz propia con permisos de uso.
- Evaluacion de agentes multimodales: usar las herramientas personalizables (clima, busqueda web) para probar flujos de llamada a funciones durante una llamada, observando como el modelo intercala consultas y conversacion.
- Despliegue en escritorio sin GPU de NVIDIA: ejecucion en Apple Silicon via mlx-vlm, permitiendo construir aplicaciones locales de vision y voz sin infraestructura en nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que no ejecuto ningun benchmark y solo aporta medidas manuales de latencia en un M3 Ultra (unos 0,2 s de escucha por segundo con camara, 0,4 s con pantalla, 0,5 s de habla por segundo y aproximadamente 100 tokens por segundo en generacion), sin cifras comparativas de MMLU, HumanEval ni GSM8K.

## Requisitos de hardware

- Memoria: aproximadamente 27 GB en llamada en directo segun el autor (algo mas en llamadas largas); el repositorio ocupa 23,1 GB en disco y la cuantizacion consume unos 26 GB con voz.
- Hardware probado: M3 Ultra; el autor advierte que un Mac mas lento puede no sostener tiempo real.
- Capacidades de Apple Silicon: ramificacion MLX, no apta para CUDA. No disponible para GPU NVIDIA ni consumer de escritorio en esta cuantizacion.
- Opciones de despliegue: mlx-vlm (fork del autor para este modelo, con soporte en pull request 3087) y mlx-audio >= 0.4.8 para la parte de audio; llama.cpp-omni para los GGUF oficiales en conversacion en directo.
- Limitacion practica: otros programas que usen la GPU provocan tartamudeo en la conversacion.
- El decodificador de voz se descarga al primer uso (aproximadamente 0,8 GB); el vocoder causal pesa 83 MB como safetensors.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Despliegue |
|---|---|---|---|---|
| MiniCPM-o-5_5-MLX-4bit (este) | 35B totales / 3B activos | no disponible | Apache-2.0 | Apple Silicon (MLX) |
| openbmb/MiniCPM-o-5_5 (original) | 35B / 3B activos | no disponible | Apache-2.0 | 16 bits, cualquier stack compatible |
| openbmb/MiniCPM-o-5_5-gguf | 35B / 3B activos | no disponible | Apache-2.0 | llama.cpp-omni, conversacion en directo |

No se dispone de datos de benchmarks para establecer comparativas de rendimiento con otros modelos omni de tamano similar en la informacion disponible.

## Limitaciones y advertencias

- La cunatizacion de 4 bits no ha sido evaluada con benchmarks; el impacto en calidad respecto al original no esta cuantificado disponible.
- Requiere un fork concreto de mlx-vlm que aun no esta en una release; la API y el repositorio pueden cambiar.
- El modelo solo soporta ingles y chino; no hay soporte declarado de castellano.
- No lee textos largos en pantalla de forma fiable: omite palabras e inventa otras; se recomienda una herramienta de OCR.
- Riesgo de alucinacion en descripciones de imagenes y transcripciones, sin evaluacion objetiva publicada.
- La clonacion de voz exige usar solo voces con permiso; el propio autor lo advierte.
- Con altavoces el modelo puede oirse a si mismo y detener la locucion; se recomienda auriculares.
- En llamadas largas la memoria de imagenes esta limitada a unos 90 s de camara o 30 s de pantalla.
- El soporte de vision, audicion y habla permanece en 16 bits, por lo que el ahorro de memoria respecto al original es parcial.
- Licencia Apache-2.0 en origen y cuantizacion; no se documentan restricciones adicionales de uso comercial, pero el cronograma y soporte del fork no tienen garantias.

## Enlaces

- Repositorio Hugging Face de la cuantizacion: https://huggingface.co/ahoybrotherbear/MiniCPM-o-5_5-MLX-4bit
- Modelo base: https://huggingface.co/openbmb/MiniCPM-o-5_5
- GGUF oficiales: https://huggingface.co/openbmb/MiniCPM-o-5_5-gguf
- mlx-vlm: https://github.com/Neywa-Labs/mlx-vlm
- Pull request de soporte: https://github.com/Neywa-Labs/mlx-vlm/pull/3087
- Fork con conversacion en directo: https://github.com/BurntToastGPT/mlx-vlm
- llama.cpp-omni: https://github.com/OpenBMB/llama.cpp-omni
- Pagina de OpenBMB: https://huggingface.co/openbmb

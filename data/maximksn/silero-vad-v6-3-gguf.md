# maximksn/silero-vad-v6.3-gguf

## Resumen

Silero VAD v6.3 en formato GGUF es una conversión del detector de actividad de voz (Voice Activity Detection, VAD) Silero v6.3 de la red de 16 kHz, empaquetado para el runtime ggml y la familia de programas `silero_vad` de transcribe.cpp. Lo publica el usuario de Hugging Face maximksn, y todo el crédito del modelo corresponde al equipo de Silero; la licencia es MIT, igual que la del original.

El modelo cumple una función acotada y muy específica: clasificar ventanas de audio como voz o no voz, con una salida de probabilidad. No es un modelo generativo de texto ni un modelo multimodal; tiene 309.633 parámetros y sus pesos se mantienen en F32 sin cuantizar ni reentrenar. Su relevancia para desarrolladores es práctica: permite integrar VAD en aplicaciones C/C++ o en pipelines de transcripción que ya usan ggml, sin depender del runtime ONNX.

La conversión se ha validado contra el fichero ONNX original: las probabilidades de ventanas de 32 ms difieren como máximo en 1,4e-6 en diez clips de prueba, según la model card. El repositorio ocupa 0,0 GB y no registra descargas ni "likes" en el momento de redactar esta ficha.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (red Silero VAD v6.3 de 16 kHz; formato GGML/GGUF) |
| Parámetros totales | 309.633 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (ventanas de audio de 32 ms) |
| Tipos de cuantización | F32 (pesos sin cuantizar) |
| Idiomas soportados | no disponible (detección de voz independiente del idioma) |
| Licencia | MIT |
| Formato de pesos | GGUF (F32) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna ni los datos de entrenamiento; indica únicamente que se trata de la red de 16 kHz de Silero VAD v6.3. El paquete GGUF se generó a partir de `src/silero_vad/data/silero_vad_16k.safetensors` en la etiqueta `v6.3`, siguiendo el diseño de conversión de `handy-computer/silero-vad-v6.2-gguf`.

No hubo reentrenamiento ni cuantización: los pesos son los originales en F32. La tarjeta reporta una verificación numérica frente al ONNX de referencia, con una diferencia máxima de 1,4e-6 en las probabilidades de ventanas de 32 ms sobre diez clips. Incluye el SHA-256 del fichero `silero-vad-v6.3-F32.gguf`: `312987f2537deaf15b75159fcf41c2097f35c53a119429f11f522fed9ebc2ba5`.

## Capacidades

- Detección de actividad de voz sobre audio a 16 kHz, con salida de probabilidad por ventana de 32 ms.
- Integración nativa con el runtime ggml y con la familia de programas `silero_vad` de transcribe.cpp.
- Compatibilidad de formato con otras conversiones GGUF de Silero VAD (mismo layout que la versión 6.2 de handy-computer).
- Función determinista de clasificación binaria voz/no voz; no genera texto.
- No dispone de tool calling, capacidades de agente ni razonamiento multi-step.
- Capacidad multilingüe: no documentada en la información proporcionada.

## Casos de uso

- Segmentación previa a transcripción: el modelo marca los tramos con voz para que un motor ASR (Whisper, por ejemplo) procese únicamente audio útil, reduciendo cómputo y errores en silencios.
- Filtrado de silencio en pipelines C/C++ con ggml: al estar en GGUF, se carga directamente en aplicaciones que ya usan ggml sin introducir ONNX Runtime como dependencia.
- Detección de inicio y fin de habla en asistentes de voz: las probabilidades por ventana de 32 ms permiten implementar lógica de endpointing con latencia baja.
- Moderación y análisis de llamadas: separar voz de ruido de fondo en grabaciones para decidir qué segmentos se envían a análisis posteriores.
- Ahorro de batería en dispositivos: ejecutar VAD local para activar el reconocedor solo cuando hay voz, en lugar de mantener el ASR siempre en marcha.
- Herramientas de transcripción en escritorio como transcribe.cpp: el paquete está pensado explícitamente para los programas `silero_vad` de este proyecto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única métrica reportada es la diferencia numérica máxima frente al ONNX de referencia: 1,4e-6 en las probabilidades de ventanas de 32 ms sobre diez clips de prueba.

## Requisitos de hardware

- VRAM estimada: no disponible; con 309.633 parámetros en F32 el modelo ocupa del orden de 1,2 MB, por lo que cabe en cualquier dispositivo.
- GPU recomendadas: no disponible; no requiere GPU, es adecuado para CPU.
- Cabe en GPU de consumo: sí, y también en microcontroladores y dispositivos embebidos.
- Opciones de despliegue: runtime ggml y la familia de programas `silero_vad` de transcribe.cpp, que es el destino declarado del paquete.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| maximksn/silero-vad-v6.3-gguf | 309.633 | no aplica (ventanas de 32 ms) | GGUF (F32) | MIT | Hugging Face (esta ficha) |
| handy-computer/silero-vad-v6.2-gguf | no disponible | no aplica | GGUF | MIT | Hugging Face |
| Silero VAD v6.3 original (snakers4/silero-vad) | no disponible | no aplica | ONNX / safetensors | MIT | GitHub y Hugging Face |

## Limitaciones y advertencias

- Modelo de nicho: solo realiza detección de voz; no sirve para transcripción ni generación.
- Conversión comunitaria no oficial: el paquete lo publica maximksn, no el equipo de Silero; conviene verificar el SHA-256 antes de usarlo en producción.
- La verificación numérica reportada cubre diez clips de prueba; no hay una evaluación exhaustiva publicada.
- Tasas de error (falsos positivos y falsos negativos) no disponibles.
- Licencia MIT: permite uso comercial, pero se debe conservar el aviso de copyright y la atribución al equipo de Silero.
- No se documentan sesgos ni idiomas; la detección de voz es independiente del idioma, pero no hay datos que lo cuantifiquen.
- Repositorio sin descargas ni "likes" registrados en el momento de la consulta, lo que dificulta evaluar su adopción.

## Enlaces

- Hugging Face: https://huggingface.co/maximksn/silero-vad-v6.3-gguf
- Repositorio Silero VAD: https://github.com/snakers4/silero-vad
- transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- Conversión de referencia: https://huggingface.co/handy-computer/silero-vad-v6.2-gguf

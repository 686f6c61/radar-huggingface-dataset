# deegoo/echo-vision-1

## Resumen

Echo Vision 1 es un modelo vision-lenguaje multimodal en formato GGUF, desarrollado por el usuario de Hugging Face deegoo, especializado en "grounding" de interfaz gráfica (identificar elementos de UI y devolver sus coordenadas) y comprensión general de pantallas para uso local en Windows. Se construye fusionando un adaptador LoRA de grounding de escritorio (rango 32, 252 tensores de atención y FFN fusionados) directamente sobre el modelo base openbmb/MiniCPM-o-4_5.

Al estar fusionado en un único GGUF más un proyector visual (mmproj), el usuario carga un solo archivo en llama.cpp sin configurar LoRA aparte, lo que simplifica el despliegue en entornos de escritorio. El modelo tiene 8.189.195.264 parámetros de pesos completos y una ventana de contexto de trabajo de hasta 8192 tokens (ampliable a 16384 en configuraciones de doble slot), y es relevante porque ofrece precisión competitiva (hasta 83,3 % en 72 objetivos reales de escritorio) en GPUs de consumo de 8-16 GB, compitiendo con modelos como GUI-Owl-1.5-8B.

La licencia Apache-2.0 del checkpoint y del modelo base facilita su uso comercial, y el modelo está orientado explícitamente a agentes de "computer use" que hacen clic y observan la pantalla en tiempo real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal vision-lenguaje (base MiniCPM-o-4_5) con LoRA de grounding fusionado |
| Parametros totales | 8.189.195.264 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens por defecto; hasta 16384 en configuracion clicks + stream (-np 3) |
| Tipos de cuantizacion | Q8_0, Q4_K_M, IQ4_XS (con imatrix); proyectores mmproj-F16 y mmproj-Q8_0 |
| Idiomas soportados | en, es |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) + GGUF mmproj |

## Arquitectura y entrenamiento

Echo Vision 1 parte de openbmb/MiniCPM-o-4_5, un modelo multimodal de 8.190 millones de parámetros que procesa entradas de imagen y texto. Sobre esta base se fusionan los pesos de un adaptador LoRA de grounding de escritorio de rango 32 (252 tensores de atención y FFN) directamente en el checkpoint, de modo que la inferencia con llama.cpp no requiere cargar un adaptador separado: solo el GGUF principal y el proyector visual (mmproj). El formato de prompt de "click grounding" espera una rejilla de coordenadas normalizada de 000 a 999, con la imagen redimensionada a 1280 px de ancho, y devuelve dos enteros de tres dígitos que representan las coordenadas relativas.

El entrenamiento de ajuste fino se apoyó en múltiples conjuntos de datos de agentes y grounding de GUI con licencias permisivas: GroundCUA (MIT), VideoCUA (MIT), GroundGUI_RL (MIT), GUI-360 (MIT), OmniAct (MIT), Roboflow UI (MIT), Aria-UI (Apache-2.0), OS-Atlas (Apache-2.0), Multimodal-Mind2Web (CC-BY-4.0) y pares sintéticos propios de Windows UI Automation (licencia MIT). No se detalla el número total de tokens de entrenamiento ni si hubo etapas de RLHF o DPO en la información disponible. La cuantización emplea imatrix, y el modelo soporta un modo de "zoom-pass" con recorte nativo alrededor de la primera predicción para refinar clics de baja confianza.

## Capacidades

- Grounding de clics en interfaz gráfica: devuelve coordenadas normalizadas 000-999 de elementos descritos en lenguaje natural.
- Comprensión general de pantallas y VQA multimodal sobre capturas de escritorio.
- Streaming de pantalla en vivo: responde preguntas sí/no sobre un flujo de un fotograma por segundo a 1024 px.
- Modo de pensamiento desactivable: permite respuestas rápidas de una frase con `enable_thinking: false`.
- Comprensión de imagen y texto en tareas conversacionales estándar.
- Multilingüe en inglés y español.
- Doble slot de servidor: un mismo archivo atiende peticiones de clic y de stream en paralelo (`-np 2` o `-np 3`).
- Soporte de API compatible con OpenAI (`/v1/chat/completions`) mediante `llama-server --jinja`.

## Casos de uso

- Automatización de escritorio en Windows: un agente describe un botón o campo y el modelo devuelve sus coordenadas exactas para que el sistema haga clic, con latencias de 209-345 ms por clic.
- Asistentes de accesibilidad: el modelo puede responder preguntas sobre lo que hay en pantalla en español e inglés, ayudando a usuarios con discapacidad visual a localizar controles.
- Agentes de computer use multi-paso: integrado en un bucle planificar-actuar-observar, el modelo localiza elementos tras cada acción sin enviar capturas a la nube.
- Monitorización de pantallas en vivo: usando el modo stream a ~0,2-0,3 s por respuesta, se pueden lanzar comprobaciones periódicas sobre una aplicación abierta.
- Pruebas E2E de interfaz: verificar que un elemento aparece en la posición esperada tras una acción, como alternativa a selectores frágiles.
- Automatización de flujos administrativos en escritorio: rellenar formularios identificando campo por campo con el prompt de ground-cua.
- Inferencia local en hardware de consumo: despliegue en GPUs de 8-16 GB sin depender de servicios externos, adecuado para entornos con requisitos de privacidad.

## Benchmarks y rendimiento

Evaluación realizada en una AMD Radeon RX 7800 XT (16 GB VRAM) con llama.cpp Vulkan, decodificación determinista a temperatura cero, con tolerancia ±4 px sobre 72 objetivos reales de escritorio de Windows 11.

| Variante | Tamaño | Carga | Precisión 1 pasada | Latencia mediana 1 pasada | Precisión zoom-pass | Latencia mediana zoom |
|---|---:|---:|---:|---:|---:|---:|
| Echo Vision 1 Q8_0 | 8,11 GB | 5,16 s | 56/72 (77,8 %) | 345 ms (p90 365 ms) | 60/72 (83,3 %) | 1.142 ms (p90 1.286 ms) |
| Echo Vision 1 Q4_K_M | 4,68 GB | 5,23 s | 51/72 (70,8 %) | 220 ms (p90 236 ms) | 58/72 (80,6 %) | 825 ms (p90 965 ms) |
| Echo Vision 1 IQ4_XS + mmproj-Q8_0 | 4,25 GB | 3,8 s | 56/72 (77,8 %) | 209 ms | 59/72 (81,9 %) | 779 ms |
| GUI-Owl-1.5-8B Q6_K (referencia, zoom) | 7,34 GB | — | — | — | 57/72 (79,2 %) | ~1.500 ms |

Streaming de pantalla (32 preguntas sí/no sobre grabaciones reales):

| Modelo | Aciertos | Tiempo/fotograma | Tiempo/respuesta | VRAM con clics + stream |
|---|---:|---:|---:|---:|
| Echo Vision 1 Q8_0 | 28/32 | 0,77 s | 0,29 s | 10,1 GB (`-c 16384 -np 3`) |
| Echo Vision 1 Q4_K_M | 29/32 | 0,72 s | 0,23 s | 6,9 GB |
| Echo Vision 1 IQ4_XS + mmproj-Q8_0 | 28/32 | 0,61 s | 0,20 s | 5,6 GB (`-c 8192 -kvu -np 3`) |
| MiniCPM-o 4.5 Q8_0 sin fine-tuning | 29/32 | 0,75 s | 0,28 s | no disponible |

## Requisitos de hardware

- Q8_0: ~10,6 GB de VRAM con mmproj-F16 y `-c 8192 -np 2 -ctk q8_0 -ctv q8_0`; GPUs de 12 GB o más.
- Q4_K_M: ~7,1 GB de VRAM; GPUs de 8-10 GB.
- IQ4_XS + mmproj-Q8_0: ~5,6 GB de VRAM con `-c 8192 -kvu -np 3`; GPUs de 8-11 GB (modo "Light" de Echo).
- GPUs recomendadas: RX 7800 XT, RTX 4070 Ti, 4080, 4090 (16 GB o más para Q8_0); GPUs de 8 GB para Q4_K_M e IQ4_XS.
- Despliegue: llama.cpp (`llama-server`) con backend Vulkan o CUDA; soporte de API compatible con OpenAI mediante `--jinja`.
- Rendimiento medido: 345 ms mediana por clic en Q8_0 y 209 ms en IQ4_XS; en zoom-pass 779-1.142 ms; streaming ~0,2-0,3 s por respuesta.
- Tiempo de carga medido: 3,8-5,23 s según cuantización.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Grounding 72 objetivos | Latencia zoom | Licencia |
|---|---|---:|---:|---:|---|
| Echo Vision 1 Q8_0 | 8,19B | 8192 | 60/72 (83,3 %) | 1.142 ms | Apache-2.0 |
| GUI-Owl-1.5-8B Q6_K | no disponible (8B nominal) | no disponible | 57/72 (79,2 %) | ~1.500 ms | no disponible |
| MiniCPM-o-4_5 Q8_0 (base) | 8,19B | no disponible | no disponible | no disponible (29/32 en stream) | Apache-2.0 |

La comparativa muestra que Echo Vision 1 Q8_0 supera a GUI-Owl-1.5-8B en precisión y velocidad de zoom-pass, y que en el modo streaming las cuantizaciones mantienen resultados cercanos a la base sin ajuste (28-29 aciertos de 32). No hay más modelos comparables en la información disponible.

## Limitaciones y advertencias

- Las cifras de precisión dependen de la cuantización: Q4_K_M baja 7,0 puntos porcentuales en precisión de primera pasada respecto a Q8_0.
- El prompt de grounding exige un formato concreto (coordenadas 000-999 e imagen redimensionada a 1280 px); usarlo con otros formatos puede degradar el resultado.
- Los clics de baja confianza o controles pequeños requieren el zoom-pass con recorte nativo para mejorar la exactitud.
- El modelo está afinado específicamente para UI de escritorio en Windows; su rendimiento en otros entornos o plataformas no está verificado.
- El modelo es multimodal de 8,19B parámetros, por lo que no cabe en GPUs de menos de 8 GB salvo cuantizaciones muy agresivas no documentadas.
- Riesgo de alucinación en descripciones de pantalla y en elementos inexistentes: no se han publicado tasas de error de falsos positivos.
- Sesgos de idioma y de temática: solo inglés y español documentados, y probablemente sesgo hacia interfaces de Windows.
- Aunque la licencia es Apache-2.0, el autor recomienda revisar el repositorio del modelo base para confirmar los términos de MiniCPM-o-4_5 antes de uso en producción comercial.
- No se especifican datos de entrenamiento en cuanto a tamaño o composición detallada más allá de la lista de datasets.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/deegoo/echo-vision-1
- Modelo base MiniCPM-o-4_5: https://huggingface.co/openbmb/MiniCPM-o-4_5
- Licencia del proyecto MiniCPM-V: https://github.com/OpenBMB/MiniCPM-V/blob/main/LICENSE

# mobilint/CenterFace

## Resumen

CenterFace es un modelo de deteccion de rostros sin anclas (anchor-free) desarrollado originalmente por Star-Clouds y empaquetado por mobilint en formato MXQ para su despliegue en la plataforma ARIES-RB. Resuelve la deteccion de caras en imagenes mediante una arquitectura de tipo CenterNet que predice mapas de calor, desplazamientos, tamanos y puntos clave faciales, sin necesidad de generar cajas de anclaje.

Este repositorio de Hugging Face no contiene los pesos en formato estandar (safetensors, ONNX, etc.), sino un artefacto compilado MXQv7 de 3,2 MB destinado a los aceleradores de mobilint. La evaluacion publicada en la model card reporta un hard_ap de 0,58407 sobre 3226 muestras del conjunto de validacion de WIDER FACE, con una retencion del 99,29 % respecto al modelo de referencia tras la compilacion.

Es relevante para desarrolladores que despliegan deteccion facial en hardware de mobilint (ARIES-RB) con modos de ejecucion single, multi, global4 y global8, y como referencia de un pipeline de compilacion y verificacion reproducible de modelos de vision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Deteccion de objetos anchor-free tipo CenterNet (CenterFace) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible (artefacto compilado MXQv7) |
| Idiomas soportados | no aplica (vision) |
| Licencia | MIT |
| Formato de pesos | MXQv7 (3.200.375 bytes); tags indican ONNX |
| Entrada / salida | Imagen; cajas, mapas de calor y landmarks faciales (segun arquitectura CenterFace) |
| Modos de ejecucion | single, multi, global4, global8 |
| SHA-256 | b6c8cba3b7e5539ffb515fce0f339931385c889335cdd3f1d39e36666babbfca |
| Libreria | mobilint |
| Pipeline | object-detection |

## Arquitectura y entrenamiento

CenterFace sigue el paradigma anchor-free de CenterNet: una red troncal convolucional genera mapas de caracteristicas a varias escalas y cabeceras que predicen un mapa de calor de centros de rostro, desplazamientos subpixel, dimensiones de la caja y puntos clave faciales (landmarks). Al no usar anclas, elimina la necesidad de ajustar hiperparametros de anchors y reduce la complejidad del postprocesado, lo que resulta adecuado para despliegue en aceleradores.

Los detalles de entrenamiento (numero de tokens o imagenes, composicion del dataset, funciones de perdida, tecnicas de aumento de datos) no estan disponibles en la informacion proporcionada. La model card solo documenta el proceso de compilacion y verificacion: el artefacto MXQv7 fue generado con la toolchain con hash 2ce0bc8a4676, release 1.5.1, run 20261205T091459Z-0b7b7e5d, con esquema de inferencia "all" y una retencion del 99,29 % en hard_ap respecto al modelo de referencia. El modelo original proviene del repositorio Star-Clouds/CenterFace.

## Capacidades

- Deteccion de rostros en imagenes (cajas delimitadoras) en escenarios de dificultad variable, incluido el subconjunto hard de WIDER FACE.
- Prediccion de puntos clave faciales (landmarks) integrada en la misma red, segun la arquitectura CenterFace.
- Deteccion anchor-free, sin generacion de propuestas ni anclas.
- Ejecucion en cuatro modos de nucleo: single, multi, global4 y global8, orientados a distintos esquemas de paralelizacion en el acelerador ARIES-RB.
- No dispone de generacion de texto, razonamiento, codigo, tool calling, capacidades de agente ni soporte multilingue, al ser un modelo puramente de vision.
- No dispone de modo de razonamiento (thinking) ni capacidades de audio.

## Casos de uso

- Control de acceso y verificacion de identidad: el modelo localiza rostros y landmarks en tiempo real sobre hardware ARIES-RB, proporcionando las cajas necesarias para el recorte y posterior comparacion biometrica.
- Analisis de aforo y conteo de personas en espacios publicos: la deteccion de caras permite estimar ocupacion en camaras fijas, con la ventaja de un artefacto de 3,2 MB y modos multi/global que escalan el procesamiento por lotes.
- Moderacion de contenido y anonimizacion: deteccion de rostros para aplicar desenfoque automatico en imagenes y videos antes de su publicacion, con landmarks que facilitan el alineado previo al difuminado.
- Sistemas de videovigilancia en el borde (edge): inferencia en dispositivos con acelerador mobilint, donde el bajo peso del modelo y la ausencia de anclas reducen el coste de postprocesado.
- Preprocesado para pipelines de reconocimiento facial: generacion de recortes alineados mediante los landmarks para alimentar modelos de embedding facial en etapas posteriores.
- Evaluacion y benchmarking de toolchains de compilacion: el repositorio sirve como caso reproducible de verificacion de retencion de precision (99,29 % en hard_ap) tras compilar a MXQ, util para validar releases de la toolchain de mobilint.
- Aplicaciones de fotografia y edicion: deteccion de caras para enfoque automatico, recorte inteligente o efectos basados en posicion de ojos y boca.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor | Conjunto | Muestras |
|---|---|---|---|---|
| WIDER FACE | hard_ap | 0,58407 | widerface/val/all-3226 | 3226 |
| WIDER FACE | Retencion hard_ap tras compilacion | 99,2928 % | widerface/val/all-3226 | 3226 |

Protocolo declarado: widerface/widerface-hard-ap@1. No se han publicado en la informacion disponible resultados para los subconjuntos easy y medium, ni comparativas con otros detectores.

## Requisitos de hardware

- El artefacto ocupa 3.200.375 bytes (aproximadamente 3,2 MB) en formato MXQv7, por lo que el peso en memoria es minimo.
- Disenado para la plataforma ARIES-RB de mobilint; no se documenta soporte para GPU convencionales (A100, H100, RTX 4090) en la informacion proporcionada.
- VRAM estimada para inferencia: no disponible. Por el tamano del artefacto, es previsible que quepa en cualquier acelerador o GPU de gama baja, pero no hay datos confirmados.
- Opciones de despliegue: runtime de mobilint con los modos single, multi, global4 y global8. No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un detector de vision).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| CenterFace (mobilint, MXQ) | Detector facial anchor-free | no disponible | no aplica | hard_ap 0,58407 en WIDER FACE val | MIT | Hugging Face (artefacto MXQ) |
| RetinaFace | Detector facial con anclas | no disponible | no aplica | no disponible en esta ficha | MIT (referencia habitual) | Ampliamente disponible |
| SCRFD | Detector facial anchor-free | no disponible | no aplica | no disponible en esta ficha | no disponible | Ampliamente disponible |
| YuNet | Detector facial ligero | no disponible | no aplica | no disponible en esta ficha | MIT | OpenCV Zoo |

Nota: los datos de los modelos comparables no provienen de la informacion proporcionada y se listan solo como referencia de categoria; no se dispone de cifras verificadas para comparar directamente.

## Limitaciones y advertencias

- El repositorio contiene un artefacto compilado MXQv7 para ARIES-RB, no pesos en safetensors ni un ONNX estandar listo para usar; su uso fuera de la plataforma mobilint no esta documentado.
- Solo se publica la metrica hard_ap en WIDER FACE; no hay datos de easy, medium, ni de otros conjuntos, lo que limita la evaluacion completa.
- No se documentan sesgos conocidos, pero como detector facial entrenado sobre WIDER FACE es previsible un rendimiento inferior en rostros pequenos, ocluidos, con angulos extremos o en condiciones de baja iluminacion.
- Riesgo de falsos positivos y falsos negativos en escenas densas; no se han publicado tasas de error por subgrupo demografico.
- La licencia MIT permite uso comercial, pero el modelo original proviene de Star-Clouds/CenterFace y conviene verificar la cadena de licencias del codigo y pesos originales.
- No se especifican requisitos de version del runtime mobilint ni compatibilidad con versiones anteriores de la toolchain.
- El modelo no incluye reconocimiento de identidad; solo deteccion y landmarks. Cualquier uso biometrico requiere modelos adicionales y cumplimiento normativo (RGPD, AI Act).

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/CenterFace
- Repositorio original: https://github.com/Star-Clouds/CenterFace
- Carpeta de archivo del modelo: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/face_detection/CenterFace

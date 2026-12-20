# duaneadam/hearteria-bp-scanner-0.8b-4bit

## Resumen

Hearteria BP Scanner 0.8B (4-bit MLX) es un ajuste fino cuantizado a 4 bits del modelo multimodal Qwen/Qwen3.5-0.8B, publicado por el usuario duaneadam. Su proposito es especializar un VLM pequeno en la lectura OCR de displays LCD de siete segmentos de tensiometros, extrayendo de forma estructurada los valores de presion sistolica (SYS), diastolica (DIA) y pulso (PULSE). El modelo devuelve un JSON compacto de una sola linea, sin bloques de codigo Markdown, lo que facilita su integracion en pipelines automaticos.

La relevancia practica del modelo radica en su despliegue en dispositivos Apple Silicon y iOS mediante la libreria mlx-swift-lm (MLXVLM), lo que permite ejecutar la inferencia en local sin depender de la nube. Con un tamano de repositorio de 0.6 GB y una latencia mediana de 302 ms en un Apple M4, el modelo esta pensado para aplicaciones de salud personal donde la privacidad de las lecturas y la velocidad de respuesta son criticas. El autor reporta una precision de coincidencia exacta del 96.2% (25/26) sobre el split de test del dataset chakibmed/bp-monitor-seven-segment.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM basado en Qwen3.5 (transformer multimodal, vision-language) |
| Parametros totales | 0.8B (segun nombre del modelo y base Qwen/Qwen3.5-0.8B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (MLX) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B, un modelo vision-language de 0.8B de parametros, cuantizado previamente a 4 bits por mlx-community/Qwen3.5-0.8B-4bit. Sobre esa base se realizo un ajuste fino especializado en OCR de displays de siete segmentos de tensiometros, con capacidad de leer pantallas LCD reflectantes grises, retroiluminadas en ambar, verde o azul, y OLED oscuras, incluyendo etiquetas de bisel, relojes, fechas, indicadores de memoria, barras de categoria de la OMS, inclinacion en perspectiva, reflejos, sombras y desenfoque.

El entrenamiento combino 1.200 imagenes sinteticas generadas de displays de tensiometros con 29 imagenes del split de desarrollo del dataset publico chakibmed/bp-monitor-seven-segment (licencia MIT). Las 26 imagenes del split de test se reservaron para evaluacion. No se dispone de informacion sobre el numero total de tokens de entrenamiento, la composicion detallada del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Lectura OCR de displays LCD de siete segmentos de tensiometros, extrayendo SYS, DIA y PULSE.
- Generacion de salida JSON compacta de una sola linea con las claves "systolic", "diastolic" y "pulse", sin bloques de codigo.
- Procesamiento de imagenes con condiciones variadas: pantallas reflectantes, retroiluminadas, OLED, inclinacion, reflejos, sombras y desenfoque.
- Modo de razonamiento desactivable mediante enable_thinking: false en el contexto de la plantilla de chat (etiquetas think).
- Capacidad multimodal image-text-to-text propia de la base Qwen3.5.
- Ejecucion local en Apple Silicon e iOS mediante mlx-swift-lm (MLXVLM).
- Soporte de conversacion multi-turno heredado de la arquitectura base.
- No se documentan capacidades de tool calling, agentes o multi-step reasoning especificas para este ajuste.

## Casos de uso

- Registro automatizado de lecturas de tension arterial en aplicaciones iOS: el usuario fotografia la pantalla del tensiometro y el modelo extrae SYS, DIA y PULSE en JSON en aproximadamente 466 ms en un iPhone 15 Pro, eliminando la introduccion manual de datos.
- Integracion en historiales medicos personales: el JSON estructurado puede almacenarse directamente en una base de datos local o sincronizarse con plataformas de salud, manteniendo la privacidad al procesarse en el dispositivo.
- Monitorizacion remota de pacientes hipertensos: el modelo permite que pacientes mayores o con movilidad reducida capturen lecturas sin necesidad de teclear valores, reduciendo errores de transcripcion.
- Telemedicina y consulta remota: el profesional sanitario puede recibir imagenes del tensiometro y obtener los valores estructurados automaticamente durante la videoconsulta.
- Validacion de datos en ensayos clinicos o estudios poblacionales: el modelo puede procesar lotes de fotografias de tensiometros para digitalizar registros en papel o pantallas, con una precision reportada del 96.2% en condiciones controladas.
- Aplicaciones de salud ocupacional: en entornos laborales con cribados de hipertension, el modelo facilita la captura rapida de lecturas en dispositivos moviles sin infraestructura de servidor.
- Asistencia a cuidadores: integrado en una app de acompanamiento, el modelo puede alertar de lecturas fuera de rango (por ejemplo, SYS > 140 o DIA > 90) tras extraer los valores de la imagen.

## Benchmarks y rendimiento

| Benchmark | Modelo | Coincidencia exacta (3 campos) | Latencia mediana |
|---|---|---|---|
| chakibmed/bp-monitor-seven-segment readings/test (26 recortes retroiluminados, @ 448) | hearteria-bp-scanner-0.8b-4bit | 25/26 (96.2%) | 302 ms |
| chakibmed/bp-monitor-seven-segment readings/test (26 recortes retroiluminados, @ 672) | Qwen3-VL-2B-Instruct-3bit (baseline) | 23/26 (88.5%) | 1.237 ms |
| Fotos completas sin recortar de OMRON HEM-7120 no vistas (8 fotos, @ 672) | hearteria-bp-scanner-0.8b-4bit | 6/8 (75.0%) (7/8 en iPhone 15 Pro) | 466 ms |
| Fotos completas sin recortar de OMRON HEM-7120 no vistas (8 fotos, @ 672) | Qwen3-VL-2B-Instruct-3bit (baseline) | 6/8 (75.0%) | 1.107 ms |

Las mediciones se realizaron en un Apple M4 con MLX 4-bit fusionado. El modelo supera al baseline Qwen3-VL-2B-Instruct-3bit en el split de test (96.2% frente a 88.5%) con una latencia cuatro veces menor (302 ms frente a 1.237 ms), y empata en precision (75.0%) sobre fotos completas no vistas con una latencia menos de la mitad (466 ms frente a 1.107 ms).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 0.6 GB en cuantizacion 4-bit.
- GPU recomendadas: Apple Silicon (M4 medido en los benchmarks; compatible con la familia M1-M4 mediante MLX).
- Cabe en GPU de consumo: si, en equipos Apple Silicon con memoria unificada; el modelo esta disenado para ejecutarse en iPhone (se reporta 7/8 en iPhone 15 Pro).
- Opciones de despliegue: mlx-swift-lm (MLXVLM) para iOS y macOS; MLX para Apple Silicon. No se documentan soportes para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: latencia mediana de 302 ms (@ 448) y 466 ms (@ 672) en Apple M4; 7/8 de precision en iPhone 15 Pro sobre fotos no vistas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision (test 26 imgs) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hearteria-bp-scanner-0.8b-4bit | 0.8B | no disponible | 96.2% (25/26) | Apache 2.0 | Hugging Face (MLX) |
| Qwen3-VL-2B-Instruct-3bit (baseline) | 2B | no disponible | 88.5% (23/26) | no disponible | Hugging Face |
| Qwen/Qwen3.5-0.8B (base) | 0.8B | no disponible | no disponible | Apache 2.0 | Hugging Face |

El modelo ajustado supera al baseline Qwen3-VL-2B-Instruct-3bit en precision y latencia pese a tener un tercio de los parametros, gracias a la especializacion en el dominio de displays de siete segmentos. Frente a la base Qwen/Qwen3.5-0.8B, el ajuste anade la capacidad especifica de extraccion estructurada de lecturas de tension arterial y el formato JSON de salida.

## Limitaciones y advertencias

- Sesgos conocidos: el modelo se entreno principalmente con datos sinteticos (1.200 imagenes) y solo 29 imagenes reales de desarrollo, por lo que puede generalizar peor a tensiometros, marcas o condiciones de iluminacion no representadas en el dataset.
- Riesgo de alucinacion: en displays con reflejos, desenfoque o angulos extremos, el modelo podria inventar valores numericos plausibles; la precision cae al 75.0% en fotos completas no vistas frente al 96.2% en recortes controlados.
- Limitaciones de contexto o idioma: no se dispone de informacion sobre la longitud de contexto ni sobre los idiomas soportados; el uso previsto es la extraccion numerica, no la generacion de texto libre.
- Restricciones de licencia: los pesos estan bajo Apache 2.0, pero incluyen ejemplos de entrenamiento del dataset chakibmed/bp-monitor-seven-segment bajo licencia MIT, cuyos terminos deben respetarse en la redistribucion.
- Caveat para produccion: el modelo no esta validado clinicamente; no debe usarse como dispositivo medico ni para diagnostico. La salida JSON debe validarse en el cliente (rangos fisiologicos, tipos de dato) antes de almacenarse o mostrarse.
- Dependencia de plataforma: el formato MLX limita el despliegue a Apple Silicon e iOS; no es directamente ejecutable en GPUs NVIDIA ni en entornos Linux sin conversion.
- El recuento de parametros no esta verificado y el modelo tiene un unico descarga y cero likes en el momento de la consulta, lo que indica una validacion comunitaria muy limitada.

## Enlaces

- Hugging Face: https://huggingface.co/duaneadam/hearteria-bp-scanner-0.8b-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Base cuantizada: https://huggingface.co/mlx-community/Qwen3.5-0.8B-4bit
- Dataset semilla: https://huggingface.co/datasets/chakibmed/bp-monitor-seven-segment

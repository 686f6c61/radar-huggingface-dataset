# lensetek/lensetek-iot-coder-3b-GGUF

## Resumen

Lensetek-IoT-Coder-3B es un modelo de lenguaje pequeno (SLM) de 3.085.938.688 parametros, afinado a partir de `Qwen/Qwen2.5-Coder-3B-Instruct` por el equipo Lensetek. Su especialidad es la ingenieria IoT de extremo a extremo: firmware para microcontroladores (Arduino, ESP32, Raspberry Pi Pico), telemetria serie y de red, filtrado y calibracion de sensores, control de actuadores con failsafe, paneles web mobile-first y exportacion verificable de diagramas de circuito en cuatro formatos (Wokwi, WireViz, Schemdraw/SKiDL hacia KiCad y Mermaid).

El modelo se distribuye en este repositorio en formato GGUF cuantizado a 4 bits (`Q4_K_M`, 1,80 GB), lo que permite ejecutarlo en CPU sobre portatiles convencionales, mini PC con Intel N100 o hosts de clase Raspberry Pi con aproximadamente 2,4 GB de RAM activa, sin dependencia de APIs en la nube. Existe un repositorio hermano con los pesos completos en BF16 (5,76 GB) para inferencia con vLLM o Transformers y para afinado con LoRA.

Es relevante ahora porque cubre un nicho concreto del desarrollo embebido con un modelo lo bastante pequeno para desplegarse en el borde, con licencia Apache 2.0 y capacidad bilingue ingles-indonesio. Su entrenamiento se realizo sobre 1.399 trayectorias deduplicadas y verificadas de forma determinista, con dos epocas completas, lo que sugiere un enfasis en la correccion tecnica mas que en la escala bruta de datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen2.5-Coder-3B-Instruct) |
| Parametros totales | 3.085.938.688 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | no disponible (entrenamiento con `seq=4096`; contexto nativo del modelo base no confirmado en la informacion) |
| Tipos de cuantizacion | GGUF `Q4_K_M` (4 bits) en este repo; BF16 en el repo base |
| Idiomas soportados | Ingles (en) e indonesio (id) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (este repo); Safetensors BF16 (repo `lensetek-iot-coder-3b`) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-Coder-3B-Instruct`, un transformer decoder-only de 3B parametros, y se afina mediante LoRA con `r=32`, `alpha=32`, tasa de aprendizaje `8e-5`, longitud de secuencia 4096 y precision `bf16` sobre GPU NVIDIA L4, durante 2 epocas completas. El conjunto de entrenamiento consta de 1.399 trayectorias deduplicadas y verificadas de forma determinista, que combinan corpus curados de Hugging Face sobre IoT, FreeRTOS, Arduino y KiCad con escenarios de ingenieria IoT generados de forma parametrica. Se reservaron 300 muestras de validacion (held-out).

La innovacion principal no esta en la arquitectura, sino en el filtrado por verificador: cada muestra de entrenamiento pasa por comprobaciones deterministas antes de incorporarse al dataset. El modelo esta ademas entrenado para evitar errores clasicos de hardware, como configurar pines de solo entrada del ESP32 (GPIO 34, 35, 36, 39) como salida o mezclar logica de 3,3 V y 5 V sin level shifting, y para no incrustar credenciales reales en firmware o JavaScript de frontend.

## Capacidades

- Generacion de firmware para Arduino Uno/Nano, ESP32/ESP8266, Raspberry Pi Pico con MicroPython y FreeRTOS, incluyendo bucles no bloqueantes con `millis()`.
- Codigo de lectura, filtrado y calibracion de sensores (DHT22, BME280, HC-SR04, humedad de suelo, TDS, PZEM-004T), con filtros de media movil, calibracion de dos puntos y guardas frente a `NaN`.
- Comunicaciones: `pyserial` multiplataforma con autodeteccion y reconexion, MQTT con Last Will and Testament, Modbus RS-485 y WebSockets.
- Control de actuadores con histeresis antichattering, PWM y servo, y apagado seguro automatico ante fallo de sensor.
- Backend con FastAPI, SQLite y puentes WebSocket, junto con interfaces HTML/CSS/JS responsivas orientadas primero a movil.
- Exportacion de diagramas en cuatro formatos: Wokwi (`diagram.json`), WireViz (`.yml`), Schemdraw/SKiDL hacia KiCad (`.svg` y `.net`) y Mermaid para arquitecturas de sistema.
- Practicas de seguridad por diseno: uso de `secrets.h`, `.env` con `os.getenv` y proxies de backend en lugar de credenciales embebidas.
- Capacidades multilingues limitadas a ingles e indonesio.
- Soporte de tool calling y de agentes multi-paso: no confirmado explicitamente en la informacion disponible, aunque el modelo companion Edge-Loop-3B esta orientado a bucles agenticos.

## Casos de uso

- Prototipado rapido de firmware para ESP32: el modelo genera bocetos completos con gestion de pines segura y bucles no bloqueantes, adecuado para validar una idea de producto en horas en lugar de dias.
- Calibracion de sensores en campo: produce rutinas de media movil y calibracion de dos puntos listas para DHT22 o BME280, con guardas frente a lecturas invalidas, lo que reduce el tiempo de puesta a punto en instalaciones de monitorizacion.
- Puente serie a backend: genera codigo `pyserial` multiplataforma con autodeteccion de puerto y reconexion, util para integrar un Arduino o Pico con un servicio FastAPI en un mini PC industrial.
- Paneles de telemetria mobile-first: crea la capa FastAPI + SQLite + WebSocket y la interfaz HTML/CSS/JS responsiva en una sola pasada, pensada para tecnicos que consultan datos desde el movil.
- Documentacion de cableado verificable: exporta `diagram.json` para simular en Wokwi o `.yml` de WireViz para fabricar el arnes, lo que permite revisar el conexionado antes de montar el hardware.
- Automatizacion industrial en red aislada: al ejecutarse en CPU con unos 2,4 GB de RAM, puede desplegarse en un nodo de borde sin salida a internet para generar o revisar logica de control Modbus RS-485 y failsafe.
- Formacion y prototipado educativo: su tamano reducido permite ejecutarlo en portatiles de estudiantes y generar ejemplos de MicroPython para Pico sin coste de API.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM para inferencia: aproximadamente 2,4 GB de RAM activa con la cuantizacion `Q4_K_M` (1,80 GB de fichero); los pesos BF16 requieren unos 5,76 GB.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para BF16 (RTX 3060/4060 en adelante); para el GGUF basta CPU, aunque una GPU acelera la generacion.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU moderna de 8 GB o mas; en CPU funciona en mini PC Intel N100 y hosts de clase Raspberry Pi.
- Opciones de despliegue: llama.cpp y Ollama para el GGUF; vLLM y Transformers para los pesos BF16; el repo declara compatibilidad con endpoints.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Lensetek-IoT-Coder-3B | 3,09B | no disponible | IoT, firmware y diagramas | Apache 2.0 | GGUF y BF16 en Hugging Face |
| Qwen2.5-Coder-3B-Instruct (base) | 3,09B | no disponible | Codigo general | Apache 2.0 | Safetensors y GGUF en Hugging Face |
| Lensetek-Edge-Loop-3B | no disponible | no disponible | Agente de borde con bucle agentico | Apache 2.0 | GGUF y BF16 en Hugging Face |

Frente a su modelo base, Lensetek-IoT-Coder-3B intercambia amplitud en codigo general por especializacion en dominio embebido y por la generacion de diagramas verificables. No se dispone de datos de rendimiento comparativo para cuantificar la diferencia.

## Limitaciones y advertencias

- Idiomas limitados a ingles e indonesio; el castellano no figura entre los idiomas soportados y su rendimiento en el seria impredecible.
- Riesgo de alucinacion en APIs de librerias y en hojas de datos de componentes poco comunes; el filtrado por verificador del entrenamiento reduce pero no elimina este riesgo.
- El contexto de entrenamiento es de 4096 tokens; no se confirma una ventana mayor en la informacion disponible, lo que limita tareas con documentos o ficheros extensos.
- Es un modelo de 3B parametros: la calidad en razonamiento complejo o en generacion de codigo fuera del dominio IoT sera inferior a la de modelos mayores.
- El codigo generado para hardware debe revisarse siempre antes de energizar circuitos; los errores de nivel logico o de pines pueden danar componentes.
- Licencia Apache 2.0, permisiva para uso comercial, pero conviene conservar los avisos de licencia y verificar las condiciones del modelo base.
- Los datos de benchmarks son inexistentes en la informacion proporcionada, por lo que no debe asumirse un rendimiento concreto sin evaluacion propia.

## Enlaces

- Repositorio GGUF: https://huggingface.co/lensetek/lensetek-iot-coder-3b-GGUF
- Repositorio base BF16: https://huggingface.co/lensetek/lensetek-iot-coder-3b
- Modelo companion Edge-Loop-3B (GGUF): https://huggingface.co/lensetek/lensetek-edge-loop-3b-GGUF
- Modelo companion Edge-Loop-3B (BF16): https://huggingface.co/lensetek/lensetek-edge-loop-3b
- Hub de aplicacion Edge AI Agent: https://huggingface.co/lensetek/lensetek-edge-ai-agent
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-3B-Instruct
- Licencia Apache 2.0: https://opensource.org/licenses/Apache-2.0

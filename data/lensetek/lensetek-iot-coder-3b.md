# lensetek/lensetek-iot-coder-3b

## Resumen

Lensetek-IoT-Coder-3B es un modelo de lenguaje especializado de 3.086 millones de parámetros, desarrollado por Lensetek como un ajuste fino (fine-tuning) de Qwen2.5-Coder-3B-Instruct. Está orientado a la ingeniería de sistemas IoT de pila completa: firmware para Arduino, ESP32, ESP8266 y Raspberry Pi Pico, protocolos de comunicación serie y MQTT, backends ligeros y generación de diagramas de circuito en múltiples formatos. Su propuesta diferencial es que incorpora de forma explícita reglas de seguridad de hardware (evitar pines de solo entrada del ESP32 como salida, distinguir niveles lógicos de 3,3 V y 5 V, no incrustar credenciales en código cliente) y exportación de diagramas en cuatro formatos validados.

El modelo se distribuye en pesos BF16 completos (5,76 GB) para servir en GPU con vLLM, Transformers o SGLang, conversión a MLX y ajuste fino con LoRA. Existe una versión cuantizada Q4_K_M en GGUF de 1,80 GB pensada para Ollama, llama.cpp y equipos sin GPU. La licencia es Apache 2.0 y los idiomas declarados son inglés e indonesio, lo que refleja el enfoque del autor hacia el mercado técnico del sudeste asiático.

Por su tamaño y especialización, es relevante para quien necesite un asistente de código embebido que quepa en hardware modesto y que priorice la corrección a nivel de pinout y protocolo sobre el conocimiento general. No es un modelo de propósito general: su valor está en el dominio acotado y en las convenciones de ingeniería que impone en sus respuestas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), ajuste fino de Qwen2.5-Coder-3B-Instruct |
| Parametros totales | 3.085.938.688 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (repo principal); GGUF Q4_K_M en repo separado; el autor menciona conversión a Q2_K–Q8_0 |
| Idiomas soportados | Ingles, indonesio |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (BF16), GGUF (Q4_K_M) |

## Arquitectura y entrenamiento

La arquitectura es la de Qwen2.5-Coder-3B-Instruct, un transformer decoder-only denso de 3.086 millones de parámetros. Lensetek no detalla en la model card la composición del dataset de ajuste fino, el número de tokens utilizados ni si se aplicaron técnicas de RLHF o DPO; esa información figura como no disponible. El autor declara que el ajuste se centró en ocho dominios de IoT de pila completa y en la generación de diagramas en cuatro formatos (Wokwi, WireViz, Schemdraw/SKiDL hacia KiCad y Mermaid).

La innovación destacable no es arquitectónica sino de dominio: el modelo incorpora convenciones de ingeniería de hardware como valores por defecto, entre ellas el uso de `millis()` no bloqueante en firmware, filtrado y calibración de sensores, gestión de Last Will and Testament en MQTT, control de actuadores con histéresis y failsafe, y la validación de diagramas Wokwi contra cortocircuitos entre VCC y GND. También se le atribuye la capacidad de exportar arneses de cableado pin a pin con colores y especificaciones de conector mediante WireViz.

## Capacidades

- Generación de firmware para Arduino, ESP32, ESP8266 y Raspberry Pi Pico, con patrones no bloqueantes basados en `millis()`.
- Programación en MicroPython y C++ para sistemas embebidos.
- Implementación de protocolos de comunicación: `pyserial`, MQTT con Last Will and Testament y Modbus RS-485.
- Filtrado, calibración y acondicionamiento de señales de sensores.
- Control de actuadores con histéresis y lógica de failsafe.
- Desarrollo de backends ligeros con FastAPI, SQLite y WebSocket.
- Generación de dashboards interactivos con enfoque mobile-first.
- Depuración de pinout y diagnóstico de conexiones de hardware.
- Exportación de diagramas de circuito en cuatro formatos: Wokwi (`diagram.json`), WireViz (`.yml`), Schemdraw/SKiDL hacia netlist KiCad y Mermaid para arquitectura de sistema.
- Buenas prácticas de seguridad de credenciales mediante `secrets.h` y `.env`.
- Soporte bilingüe técnico inglés-indonesio.
- No se documenta soporte explícito de tool calling ni de razonamiento agéntico multi-paso en esta variante; el autor remite a un modelo compañero (Lensetek-Edge-Loop-3B) para bucles agénticos.

## Casos de uso

- Prototipado rápido de firmware ESP32: el modelo genera sketches completos con gestión no bloqueante de temporizadores y advertencias sobre pines de solo entrada (GPIO 34, 35, 36, 39), lo que reduce errores de cableado en la primera iteración.
- Generación de diagramas de conexión para documentación: a partir de una descripción textual del circuito, produce un `diagram.json` de Wokwi validado contra cortocircuitos y un arnés WireViz con colores de cable, útil para traspasar el diseño a un técnico de montaje.
- Integración de sensores en pipelines de telemetría: genera código de lectura calibrada y publicación por MQTT con Last Will and Testament, adecuado para nodos que deben reportar estado de conexión a un broker.
- Backend de panel de control para dispositivos: produce servicios FastAPI con SQLite y WebSocket y una interfaz mobile-first, lo que permite tener un panel funcional sin salir del stack Python.
- Migración de prototipo a netlist KiCad: mediante Schemdraw y SKiDL genera esquemáticos vectoriales y un netlist `.net` importable en KiCad, lo que facilita pasar de breadboard a placa.
- Asistencia en depuración de hardware: dado un pinout y una descripción de síntomas, el modelo razona sobre niveles lógicos de 3,3 V frente a 5 V y sobre conflictos de pines para proponer correcciones.
- Formación y documentación técnica en indonesio e inglés: al ser bilingüe en el dominio, sirve para redactar guías de montaje y SOP para equipos técnicos en ambos idiomas.
- Despliegue en entornos con recursos limitados: la variante GGUF Q4_K_M de 1,80 GB corre en CPU con menos de 2,5 GB de RAM, lo que permite usarlo en un mini PC o portátil sin GPU durante el trabajo de campo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye un apartado titulado "Live Benchmark (v1 vs Stock Qwen2.5-Coder-3B-Instruct)" que aparece truncado en la información proporcionada, por lo que no es posible reproducir cifras concretas.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 6,2 GB de pesos más overhead de activaciones y caché KV; en la práctica, unos 8 GB de VRAM para contexto moderado.
- VRAM estimada en Q4_K_M: alrededor de 1,80 GB de pesos; el autor indica que funciona con menos de 2,5 GB de RAM en CPU.
- GPU recomendadas para BF16: A100, H100, L40S o RTX 4090 para servicio concurrente; RTX 3060 de 12 GB o RTX 4070 en adelante para inferencia individual.
- Cabe en GPU de consumo: sí, en BF16 en tarjetas con 8 GB o más (RTX 3060 Ti, RTX 3070, RTX 4060 Ti 16 GB); en Q4_K_M funciona incluso en CPU.
- Opciones de despliegue: vLLM, Transformers, SGLang para BF16; llama.cpp y Ollama para GGUF; conversión a MLX para Apple Silicon.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Lensetek-IoT-Coder-3B | 3,086 mil M | No disponible | IoT, firmware, diagramas de circuito | Apache 2.0 | Hugging Face (BF16 y GGUF) |
| Qwen2.5-Coder-3B-Instruct | 3,086 mil M | 32.768 tokens (según el modelo base) | Codigo general | Apache 2.0 | Hugging Face |
| Lensetek-Edge-Loop-3B | 3,086 mil M (derivado) | No disponible | RAG industrial air-gapped y bucles de herramientas | Apache 2.0 | Hugging Face (BF16 y GGUF) |
| Modelos locales de 7B-14B | 7.000-14.000 M | Variable | Codigo y razonamiento general | Variable | Hugging Face |

Frente a Qwen2.5-Coder-3B-Instruct, el modelo de Lensetek intercambia amplitud de conocimiento general por precisión en el dominio IoT, con reglas de seguridad de pinout y formatos de diagrama que el modelo base no garantiza. Frente a modelos de 7B-14B, ofrece un consumo de memoria mucho menor a costa de capacidad de razonamiento general. La variante Edge-Loop-3B del mismo autor cubre el caso agéntico que esta versión no aborda explícitamente.

## Limitaciones y advertencias

- El modelo está ajustado para un dominio estrecho; su rendimiento en tareas de código general o razonamiento abstracto probablemente sea inferior al del modelo base, aunque no se aportan métricas que lo cuantifiquen.
- Solo declara inglés e indonesio; el rendimiento en castellano no está documentado y no debería asumirse.
- No se especifica la longitud de contexto soportada en la model card; conviene verificar la configuración del modelo base antes de diseñar flujos con ventanas largas.
- No se documenta soporte de tool calling ni de razonamiento multi-paso; para flujos agénticos el autor remite a un modelo compañero distinto.
- Riesgo de alucinación en referencias de hardware: aunque el modelo aplica reglas de pinout, las hojas de datos, números de pin y especificaciones eléctricas concretas deben verificarse siempre contra la documentación del fabricante antes de llevarlas a producción.
- La validación de diagramas Wokwi contra cortocircuitos VCC-GND es una comprobación declarada por el autor, no una garantía formal; los diseños deben revisarse manualmente.
- Licencia Apache 2.0: permite uso comercial y modificaciones con atribución; no impone restricciones adicionales conocidas.
- El modelo tiene un volumen de descargas muy bajo y ninguna valoración en el momento de la consulta, por lo que la validación por parte de la comunidad es escasa.

## Enlaces

- Repositorio principal (BF16): https://huggingface.co/lensetek/lensetek-iot-coder-3b
- Versión cuantizada GGUF Q4_K_M: https://huggingface.co/lensetek/lensetek-iot-coder-3b-GGUF
- Modelo compañero Edge-Loop-3B (GGUF): https://huggingface.co/lensetek/lensetek-edge-loop-3b-GGUF
- Modelo compañero Edge-Loop-3B (BF16): https://huggingface.co/lensetek/lensetek-edge-loop-3b
- Hub de aplicación Edge AI Agent: https://huggingface.co/lensetek/lensetek-edge-ai-agent
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-3B-Instruct
- Texto de la licencia Apache 2.0: https://opensource.org/licenses/Apache-2.0

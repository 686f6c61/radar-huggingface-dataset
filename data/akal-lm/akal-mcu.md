# akal-lm/Akal-MCU

## Resumen

Akal-MCU es una línea de modelos de lenguaje ultraligeros orientados a la comprensión de comandos en indonesio y a su ejecución directa sobre microcontroladores (MCU) sin sistema operativo, sin GPU y sin dependencias externas más allá de la librería estándar de C. Lo desarrolla la iniciativa Akal LM (huggingface.co/akal-lm), firmado por Muhammad Luqni Baehaqi, y se publica bajo licencia Apache 2.0 con el identificador `akal-lm/Akal-MCU`.

El modelo resuelve un problema muy concreto: interpretar instrucciones en lenguaje natural indonesio (encender una bomba, fijar la temperatura de un aire acondicionado, activar una parada de emergencia) y traducirlas a acciones discretas o a JSON estructurado que un firmware pueda consumir directamente sobre GPIO o relés. Para ello emplea una arquitectura propietaria denominada "Dual-Tier", con un router de coincidencia rápida (Tier 1) y un pequeño modelo de lenguaje (Tier 2, Tiny-1M) que genera la salida estructurada cuando el router no basta.

Su relevancia radica en las cifras de huella: el Tier 1 Q4_0 ocupa 9,28 KB de flash y 1,33 KB de RAM, y el Tier 2 Q4_0 ocupa 481,53 KB de flash con 132 KB de RAM para la caché KV en INT8. Esto permite ejecutarlo en placas como Wemos D1 Mini (ESP8266), RP2040, nRF52840, STM32F1/F4/H7 y ESP32, con un runtime en C99 puro compilado con `gcc -std=c99 -O3`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dual-Tier: Tier 1 router de coincidencia (Q4_0 o INT8) + Tier 2 Tiny-1M (transformer cuantizado, detalles de capas no disponibles) |
| Parametros totales | No disponible (Tier 2 denominado "Tiny-1M"; el número exacto de parámetros no se especifica) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_0 e INT8 (pesos); caché KV en INT8 (Q4_0) o FP32 (INT8) |
| Idiomas soportados | Indonesio (código `id`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Cabeceras C (`akal_mcu_router_q4.h`, `akal_mcu_router.h`) y binarios propios (`akal_mcu_tinylm_q4.bin`, `akal_mcu_tinylm.bin`) para runtime C99 |

## Arquitectura y entrenamiento

La arquitectura Dual-Tier separa el enrutado rápido de la generación estructurada. El Tier 1 es un router de coincidencia que clasifica comandos frecuentes y los mapea a acciones directas (`POMPA_ON`, `EMERGENCY_STOP`), con 21/21 aciertos en la batería de pruebas declarada, tanto en Q4_0 como en INT8. El Tier 2, Tiny-1M, es un modelo de lenguaje pequeño que produce salidas JSON con campos como `act`, `dev`, `loc`, `val`, `spd` y `dur` cuando la instrucción requiere parámetros.

El runtime está escrito en C99 puro, sin `malloc` en el Tier 1, y se compila con `gcc -std=c99 -O3 -Wall -Wextra` sin avisos. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO; esos datos figuran como no disponibles. Sí se menciona un paper de investigación asociado, `Akal_Vol5_MCU_IoT_Research_Paper.pdf` (Volumen 5, diciembre de 2026), que describe la arquitectura, la cuantización Q4_0 y el runtime.

## Capacidades

- Comprensión de comandos en indonesio para domótica e IoT: encendido y apagado de dispositivos, ajuste de parámetros y control de duración.
- Generación de JSON estructurado con esquema fijo (`act`, `dev`, `loc`, `val`, `spd`, `dur`).
- Enrutado rápido de comandos críticos con respuesta directa a GPIO o relé (camino Tier 1).
- Detección de comandos de emergencia con parada inmediata (`EMERGENCY_STOP`).
- Ejecución 100 % offline sin sistema operativo, sin GPU y sin librerías externas.
- Portabilidad entre plataformas: ESP8266, ESP32/ESP32-S3, RP2040/RP2350, STM32, nRF52840, Arduino AVR y Teensy.
- No dispone de tool calling genérico, razonamiento multi-paso, visión, audio ni modo de pensamiento; sus capacidades se limitan al dominio de comandos descrito.

## Casos de uso

- Automatización de riego en jardinería o agricultura: el Tier 2 traduce "nyalakan pompa blok c selama 20 menit" a `{"act":"on","dev":"pompa","loc":"blok_c","dur":20}` y el firmware activa el relé durante 20 minutos. Es adecuado porque el modelo cabe en RP2040 o ESP32 sin PSRAM.
- Control de climatización en aulas u oficinas: la instrucción "set suhu ac aula ke 23 derajat" se convierte en `{"act":"set","dev":"ac","loc":"aula","val":23}` y se envía por infrarrojos o por bus al equipo. La salida JSON fija evita ambigüedad en el parseo.
- Parada de emergencia en líneas de montaje o maquinaria: el Tier 1 reconoce "bahaya darurat hentikan semua mesin" y emite `EMERGENCY_STOP` con latencia estimada inferior a 1 ms en ESP32/STM32, lo que permite cortar relés sin depender de un servidor.
- Pasarela de voz para hogar conectado en placas de bajo coste: un ESP8266 con Wemos D1 Mini ejecuta el router Q4_0 (9,28 KB de flash) para comandos simples como encender o apagar luces, sin conexión a internet.
- Control de ventilación industrial con parámetros: "hidupkan kipas gudang level 3 selama 15 menit" se resuelve con el Tier 2 en `{"act":"on","dev":"kipas","loc":"gudang","spd":3,"dur":15}`, lo que permite ajustar velocidad y duración desde lenguaje natural.
- Prototipado de interfaces en indonesio para dispositivos de bajo consumo: el runtime C99 se compila en Linux, macOS, ARM o RISC-V, de modo que el mismo código que se prueba en escritorio se despliega después en el MCU.
- Sistemas de acceso o señalización en edificios: el router Tier 1 puede mapear comandos cortos a acciones de apertura, cierre o aviso, con 1,33 KB de RAM y sin asignación dinámica de memoria.

## Benchmarks y rendimiento

Los datos publicados en la model card, medidos con el runtime C99 en x86_64, son los siguientes:

| Modulo y variante | Flash ROM | RAM / KV-Cache | Precision declarada | Objetivo MCU |
|---|---:|---:|---|---|
| Tier 1 Router Q4_0 | 9,28 KB (`PROGMEM`) | 1,33 KB (sin `malloc`) | 21/21 (100 %) | Wemos D1 Mini (ESP8266), STM32F1, AVR, RP2040, ESP32 |
| Tier 1 Router INT8 | 17,58 KB | 1,33 KB | 21/21 (100 %) | ESP32, STM32F4, RP2040 |
| Tier 2 Tiny-1M Q4_0 | 481,53 KB | 132 KB (KV INT8) | 100 % JSON / 96 % EM (48/50) | RP2040, nRF52840, STM32F4/H7, ESP32 sin PSRAM |
| Tier 2 Tiny-1M INT8 | 875,03 KB | 512 KB (KV FP32) | 100 % JSON / 100 % EM (50/50) | ESP32-S3 con PSRAM, ESP32-P4, STM32H7, Linux |

Rendimiento declarado:

| Metrica | Valor |
|---|---|
| Latencia Tier 1 Q4_0 (x86_64) | 14,36 µs por inferencia (estimación < 1 ms en ESP32/STM32) |
| Throughput Tier 2 Q4_0 (x86_64, 1 hilo) | 881,4 tok/s; 58,41 ms de media por comando JSON |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM: no aplica; el modelo no requiere GPU. El consumo se mide en flash y RAM del microcontrolador.
- Tier 1 Q4_0: 9,28 KB de flash y 1,33 KB de RAM. Cabe en ESP8266 (Wemos D1 Mini), Arduino AVR, STM32F1, RP2040 y ESP32.
- Tier 1 INT8: 17,58 KB de flash y 1,33 KB de RAM. Recomendado para ESP32, STM32F4 y RP2040.
- Tier 2 Q4_0: 481,53 KB de flash y 132 KB de RAM con KV en INT8. Cabe en RP2040, nRF52840, STM32F4/H7 y ESP32 sin PSRAM.
- Tier 2 INT8: 875,03 KB de flash y 512 KB de RAM con KV en FP32. Requiere ESP32-S3 con PSRAM, ESP32-P4, STM32H7 o un entorno Linux.
- Despliegue: compilación directa con `gcc -std=c99 -O3` en Linux, macOS, ARM o RISC-V; en Arduino IDE mediante el sketch `wemos_d1_mini_example.ino` para Wemos D1 Mini. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 14,36 µs por inferencia en Tier 1 Q4_0 (x86_64) y 881,4 tok/s en Tier 2 Q4_0 (x86_64, un hilo); en MCU se estima menos de 1 ms para Tier 1, sin cifra publicada para Tier 2.

## Comparativa con modelos similares

No se han identificado en la información disponible modelos comparables de la misma categoría (modelos de lenguaje para microcontroladores con soporte de indonesio y runtime C99). Como referencia de categoría, los modelos TinyML de detección de palabras clave o los clasificadores de intención para MCU no ofrecen generación de JSON estructurado ni enrutado dual; no se dispone de datos de benchmarks cruzados para establecer una comparación cuantitativa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Akal-MCU (Tier 1 + Tier 2) | No disponible (Tier 2 "Tiny-1M") | No disponible | Apache 2.0 | Hugging Face (akal-lm/Akal-MCU) |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El modelo solo soporta indonesio (`id`); no se declara soporte de otros idiomas.
- El dominio está restringido a comandos de control de dispositivos y generación de JSON con esquema fijo; no es un LLM de propósito general y no se debe usar para razonamiento abierto, código o matemáticas.
- No se han publicado detalles sobre el dataset de entrenamiento, el número de tokens ni el proceso de alineación, lo que impide evaluar sesgos y riesgo de alucinación con rigor.
- La precisión declarada (96 % EM en Q4_0 y 100 % EM en INT8) se mide sobre un conjunto de 50 comandos; no hay datos sobre robustez ante variaciones léxicas, errores ortográficos o ruido de entrada.
- La cuantización Q4_0 reduce la precisión frente a INT8 (48/50 frente a 50/50 en coincidencia exacta), por lo que en aplicaciones críticas conviene validar el conjunto de comandos esperado.
- El repositorio figura con 0 descargas y 0 likes en el momento de la consulta, y el tamaño del repo se indica como 0.0 GB; conviene verificar la integridad de los artefactos antes de desplegar en producción.
- La licencia Apache 2.0 permite uso comercial, pero no se especifican garantías ni soporte del autor.
- El paper asociado está fechado en diciembre de 2026 y la model card se creó el 25 de diciembre de 2026; se recomienda contrastar las cifras declaradas con una reproducción propia antes de adoptar el modelo.

## Enlaces

- Hugging Face: https://huggingface.co/akal-lm/Akal-MCU
- Organización Akal LM: https://huggingface.co/akal-lm
- Paper de investigación (referenciado en la model card): `Akal_Vol5_MCU_IoT_Research_Paper.pdf` en el repositorio del modelo
- Ejemplo para Wemos D1 Mini: `router/wemos_d1_mini_example.ino` en el repositorio del modelo
- Cabecera del router Q4_0: `router/akal_mcu_router_q4.h`
- Binario Tier 2 Q4_0: `tinylm/akal_mcu_tinylm_q4.bin`

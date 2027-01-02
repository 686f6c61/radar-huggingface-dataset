# na8ve/pico-byte-lm-6k

## Resumen

`pico-byte-lm-6k` es un modelo de lenguaje a nivel de byte desarrollado por na8ve Lab, pensado para completar comandos de protocolos maquina-maquina muy cortos (por ejemplo, `CMD:TEMP>` → `OK:24.5C`) generando un byte cada vez. Utiliza una arquitectura minGRU de 2 capas con anchura 16 y embeddings atados, con un vocabulario de 256 bytes, y ocupa apenas 6.464 bytes en disco con 124 bytes de RAM en tiempo de ejecución sobre un MCU de 32 bits.

Es relevante porque representa el extremo minimo de la inferencia TinyML: no se carga en `transformers` ni en ninguna libreria Python, sino mediante un runtime C99 abierto del proyecto picoGRU (etiqueta v1.0.4). Su proposito no es competir en calidad de lenguaje, sino servir de plantilla verificable para entrenar modelos de protocolo propios con na8ve Studio. La licencia del artefacto publicado es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | minGRU, 2 capas, anchura 16, embeddings atados |
| Parametros totales | No disponible (tamano de archivo de 6.464 bytes; el modelo card no desglosa el numero de parametros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (formato nativo en bytes con `.mgru` ABI v1; no se documenta cuantizacion) |
| Idiomas soportados | No disponible (modelo a nivel de byte sobre protocolos, no modelado como idioma natural) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.mgru` ABI v1 con CRC-16, mas `pico-byte-lm-6k.meta.json` |

## Arquitectura y entrenamiento

La arquitectura es minGRU (una variante minimalista de GRU), con 2 capas, anchura 16 y embeddings atados, segun el modelo card. El vocabulario cubre 256 bytes, por lo que la generacion es puramente a nivel de byte. El archivo pesa 6.464 bytes, con formato `.mgru` ABI v1 e integridad CRC-16, y el runtime consume 124 bytes de RAM en un MCU de 32 bits.

El entrenamiento se realizo sobre `protocol_corpus.txt` en `training/demos/pico-byte-lm-6k/` del repositorio picoGRU, un corpus de 16 lineas de comandos UART. No se documentan volumen de tokens, composicion del dataset ni procesos de RLHF o DPO. La guia del modulo 02 explica como entrenar un modelo sobre un protocolo propio con na8ve Studio. La evaluacion se verifico en PC con el runtime C99 abierto, comprobando prefijos de respuesta esperados del `.meta.json`; no hay medicion en silicio publicada para este modelo, aunque comparte forma con pico-byte-gen-6k, que si esta medido en dos placas.

## Capacidades

- Generacion de texto a nivel de byte: completa comandos de protocolo cortos byte a byte.
- Completado de comandos de UART: el ejemplo del modelo card es `CMD:TEMP>` → `OK:24.5C`.
- Prompts entrenados adicionales: `CMD:PING>` (`PONG:OK`), `CMD:HUM>` (`OK:48.0%`) y `CMD:LED:ON>` (`ACK:GPIO1=1`).
- Ejecucion en microcontrolador mediante runtime C99, sin dependencias de Python ni de `transformers`.
- No se documentan tool calling, function calling, capacidades de agente, razonamiento multi-paso ni multilingue.

## Casos de uso

- Maquetacion de respuestas de protocolo en firmware: se usa el modelo como referencia de formato para respuestas de comandos UART; el propio modelo card indica que los valores deben inyectarse en firmware.
- Plantilla de entrenamiento de protocolos propios: se replica el pipeline de `protocol_corpus.txt` y la guia del modulo 02 para entrenar un modelo con comandos personalizados.
- Pruebas de integracion de runtime TinyML: se ejecuta con el ejemplo `host_quickstart/pico_run` para validar el runtime C99 y el formato `.mgru` con CRC-16.
- Generacion de respuestas de telemetria estaticas en dispositivos de bajo consumo: dado su consumo de 124 bytes de RAM, puede embeberse en MCU de 32 bits para respuestas de ejemplo durante desarrollo.
- Demostracion educativa de language modeling minimo: ilustra un LM byte-level con 2 capas y anchura 16 para explicar tokenizacion por bytes, embeddings atados y arquitecturas GRU/RNN.
- Validacion de formatos de comando en bancos de pruebas: sirve para comprobar que un parser de comandos acepta respuestas como `PONG:OK` o `ACK:GPIO1=1` antes de conectar hardware real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El modelo card solo indica verificacion en PC contra prefijos de respuesta esperados del `.meta.json`, y que no hay mediciones en silicio para este modelo concreto (aunque comparte forma con pico-byte-gen-6k, medido en dos placas).

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo ocupa 6.464 bytes en almacenamiento y 124 bytes de RAM en tiempo de ejecucion sobre MCU de 32 bits.
- GPU recomendadas: no aplica; no requiere GPU.
- Cabe en microcontrolador: si, disenado para MCU de 32 bits y para ejecutarse en PC con el runtime C99 abierto.
- Opciones de despliegue: runtime C99 de picoGRU (etiqueta v1.0.4), incluido el ejemplo `host_quickstart/pico_run`; no se soporta en `transformers`, vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; no se publican mediciones de silicio para este modelo.

## Comparativa con modelos similares

| Modelo | Arquitectura | Tamano | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `na8ve/pico-byte-lm-6k` | minGRU 2 capas, anchura 16, byte-level | 6.464 bytes | No disponible | Apache-2.0 | Hugging Face |
| `na8ve/pico-byte-gen-6k` | minGRU, misma forma (2 capas, 16, embeddings atados) | 6.464 bytes | No disponible | No disponible | Hugging Face |
| Otros modelos TinyML de protocolo | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Es una demostracion del formato entrenada sobre 16 lineas; no es un modelo general.
- Los valores que genera (por ejemplo, `24.5C`) provienen de su corpus de entrenamiento, no son lecturas reales; un dispositivo debe inyectar el valor en firmware.
- Es puramente generativo: no hay mecanismo que limite lo que escribe ante comandos nunca vistos.
- No se documentan sesgos conocidos; el riesgo de alucinacion es alto fuera de los prompts entrenados.
- No se documentan idiomas soportados; no debe emplearse como modelo de lenguaje natural.
- No se documenta la longitud de contexto.
- La licencia del artefacto publicado es Apache-2.0, pero el modelo card advierte que los modelos entrenados con el tier gratuito de na8ve Studio estan limitados a uso personal y de investigacion no comercial segun `LICENSE-SDK.txt`; conviene revisar ese archivo antes de reentrenar para uso comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/na8ve/pico-byte-lm-6k
- Modelo hermano pico-byte-gen-6k: https://huggingface.co/na8ve/pico-byte-gen-6k
- Repositorio picoGRU (etiqueta v1.0.4): https://github.com/na8ve/picoGRU/tree/v1.0.4

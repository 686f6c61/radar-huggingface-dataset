# atachi-iroha/esp32-dialogue-model

## Resumen

ESP32 Dialogue Model es un modelo de lenguaje de 15,5 millones de parametros especializado en conversacion diaria en ingles, disenado para ejecutarse de forma completamente offline sobre una placa ESP32-S3 N16R8 (16 MB de Flash y 8 MB de PSRAM). Lo desarrolla el autor atachi-iroha y se publica bajo licencia MIT, con el codigo fuente, el firmware y los scripts de entrenamiento en un repositorio de GitHub externo.

El modelo resuelve un problema muy concreto: ofrecer generacion de texto conversacional en microcontroladores con recursos extremadamente limitados, sin depender de la nube. Para ello emplea una arquitectura tipo Llama con cuantizacion INT4 en grupos de 128, lo que reduce los pesos a unos 7,74 MiB, compatibles con la Flash del ESP32-S3. El firmware expone tres interfaces: chat por puerto serie, chat web mediante punto de acceso WiFi y una API compatible con OpenAI servida por la propia placa.

Su relevancia radica en que demuestra que un modelo de 15,5M de parametros puede ejecutar inferencia local en hardware de menos de 10 euros, con una ventana de contexto de 512 tokens y una velocidad estimada de 2 a 4 tokens por segundo. Es una pieza adecuada para prototipos de voz o texto en dispositivos empotrados, no para cargas de produccion exigentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder tipo Llama (transformer denso) |
| Parametros totales | 15,5 M |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | INT4 con cuantizacion por grupos de tamano 128 |
| Idiomas soportados | Ingles |
| Licencia | MIT (codigo y pesos); el corpus LANA-CASE no se distribuye |
| Formato de pesos | `model.bin` (INT4 + tokenizer), `esp32_model_v2.pt` (checkpoint PyTorch), `tokenizer.json` (BPE byte-level de 8.192 tokens) |

Detalles adicionales de arquitectura: dimension 384, 8 capas, 8 cabezas de atencion con GQA de 2 cabezas KV, capa SwiGLU con hidden de 1024, RoPE, RMSNorm y embeddings atados (tied embeddings). El paquete `esp32-flash-package.zip` incluye bootloader, tabla de particiones, firmware y `model.bin` listo para flashear.

## Arquitectura y entrenamiento

El modelo sigue el esquema de un decoder transformer denso al estilo Llama, con normalizacion RMSNorm, activacion SwiGLU, embeddings atados entre entrada y salida y atencion con query grouping (GQA) para reducir el coste de las cabezas KV. La ventana de contexto es de 512 tokens y el tokenizador es un BPE byte-level de 8.192 tokens.

El entrenamiento se realizo en una configuracion dual T4 de Kaggle en dos fases. La fase 1 duro 136.879 pasos con una mezcla de TinyStories y datos de dialogo ponderada x3, alcanzando una perdida de aproximadamente 1,62. La fase 2 duro 48.437 pasos solo con datos de dialogo y calculando la perdida unicamente sobre las respuestas del asistente (assistant-only loss), con una perdida final de aproximadamente 0,59. El corpus de dialogo utilizado es LANA-CASE v1.0, obtenido bajo un acuerdo de uso autorizado, no redistribuible y no incluido en el repositorio; solo se publican los pesos entrenados, el firmware y el codigo.

## Capacidades

- Generacion de texto conversacional en ingles para charla diaria de baja complejidad.
- Razonamiento limitado: el modelo esta orientado a small-talk y puede desviarse del tema.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues limitadas al ingles.
- Interfaz de chat por puerto serie, chat web via punto de acceso WiFi y API compatible con OpenAI servida por la placa.
- Ejecucion completamente offline en el microcontrolador, sin dependencias de nube.
- No se documentan capacidades de vision, audio ni modo de razonamiento extendido (etiquetas think).

## Casos de uso

- Prototipos de asistente conversacional en dispositivos empotrados: el modelo cabe en la Flash del ESP32-S3 (unos 7,74 MiB en INT4) y permite mantener charla basica en ingles sin conexion a internet, util para demos de producto o pruebas de concepto.
- Juguetes interactivos y dispositivos de escritorio: con 2 a 4 tokens por segundo estimados, es viable para respuestas cortas en un gadget que responde a comandos de voz o texto traducidos a peticiones al modelo.
- Automatizacion de hogar con interfaz conversacional: el firmware expone una API compatible con OpenAI en la red local, de modo que otros servicios pueden enviar peticiones al microcontrolador para generar respuestas simples o confirmaciones.
- Educacion y aprendizaje de IA embebida: el repositorio publica scripts de entrenamiento y firmware, lo que permite a estudiantes reproducir el pipeline completo (tokenizador, cuantizacion INT4, despliegue en ESP-IDF v5.3.2) y entender el ciclo de vida de un modelo en un MCU.
- Investigacion sobre cuantizacion extrema: el modelo sirve como banco de pruebas para evaluar el impacto de INT4 con grupos de 128 en un transformer de 15,5M de parametros y contexto de 512 tokens.
- Sistemas de kiosco o informacion local en LAN: al no requerir HTTPS ni autenticacion, puede desplegarse en una red interna para ofrecer respuestas conversacionales basicas en entornos controlados, siempre que no se exponga a internet.
- Pruebas de integracion de APIs OpenAI-compatibles: permite validar clientes y pipelines que esperan el formato de la API de OpenAI contra un backend local de bajo coste antes de pasar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: no aplica GPU; el modelo ocupa aproximadamente 7,74 MiB en INT4 y se ejecuta en la PSRAM (8 MB) y Flash (16 MB) de un ESP32-S3 N16R8.
- GPU recomendadas: no aplica para inferencia; el entrenamiento se realizo en dos T4 de Kaggle.
- Cabe en GPU de consumo: no aplica, el objetivo es el microcontrolador ESP32-S3.
- Opciones de despliegue: firmware propio sobre ESP-IDF v5.3.2, con paquete de flasheo (`esp32-flash-package.zip`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: aproximadamente 2 a 4 tokens por segundo en ESP32-S3, segun el autor.
- Nota: el autor indica que una ejecucion completa de flasheo y chat en hardware real no habia sido verificada en el momento de la publicacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Despliegue objetivo |
|---|---|---|---|---|
| ESP32 Dialogue Model | 15,5 M | 512 tokens | MIT | ESP32-S3 N16R8 (offline) |
| TinyStories-based models (referencia del propio entrenamiento) | Variable, tipicamente decenas de millones | Variable | Variable segun autor | GPU/CPU |
| Modelos Llama pequenos (p. ej. Llama 3.2 1B) | 1.000 M o mas | 128K tokens | Licencia Llama | GPU/CPU, no cabe en ESP32-S3 |

No se dispone de datos comparativos de rendimiento publicados para este modelo frente a alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo muy pequeno (15,5M de parametros): nivel de charla trivial, con tendencia a salirse del tema.
- Solo ingles; no se documenta soporte de otros idiomas.
- Ventana de contexto muy corta (512 tokens), insuficiente para conversaciones largas o documentos.
- Una sola peticion simultanea; no esta pensado para concurrencia.
- Sin HTTPS ni autenticacion en la API expuesta por la placa: uso exclusivo en red local, nunca reenviar puertos a internet.
- El corpus de entrenamiento (LANA-CASE v1.0) no es redistribuible y no se incluye; quien quiera reentrenar debe solicitar acceso o sustituirlo por otro corpus.
- El firmware compila con ESP-IDF v5.3.2, pero el autor no habia verificado una ejecucion completa de flasheo y chat en hardware real en el momento de la publicacion.
- Riesgo de alucinacion inherente a un modelo de este tamano; no debe usarse para tareas factuales o criticas.
- La licencia MIT cubre codigo y pesos, pero no el corpus LANA-CASE.

## Enlaces

- Hugging Face: https://huggingface.co/atachi-iroha/esp32-dialogue-model
- Repositorio GitHub (codigo, firmware y scripts de entrenamiento): https://github.com/DengXiaoping8964/esp32-dialogue-model

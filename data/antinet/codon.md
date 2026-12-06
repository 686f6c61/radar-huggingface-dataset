# Antinet/codon

## Resumen

Antinet Codon Beta es un modelo de lenguaje conversacional de 54 millones de parámetros diseñado para ejecutarse íntegramente en un microcontrolador ESP32-S3, sin conexión de red y sin intervención de un host. Lo desarrolla Antinet y se distribuye bajo licencia Apache 2.0 con el identificador `Antinet/codon` en Hugging Face. Su propuesta es radical: inferencia completa en un chip de 16 MB de flash y 8 MB de PSRAM, con pesos cuantizados a 2 bits (incluyendo pesos ternarios) y una caché de clave-valor en int8.

El modelo resuelve un nicho muy concreto: despliegues air-gapped, embebidos y de privacidad estricta donde no es aceptable enviar datos a la nube ni depender de un ordenador anfitrión. Con una arquitectura transformer de 20 capas, anchura 576, feed-forward de 768 y atención con 8 cabezas de consulta que comparten una única cabeza de clave-valor (GQA), el modelo ofrece 512 tokens de contexto y un vocabulario de 24.576 tokens.

Es relevante ahora porque demuestra que la generación de texto puede llevarse al extremo del borde físico: 2,3 a 2,5 tokens por segundo en la propia placa, con la primera respuesta entre 3 y 5 segundos tras el mensaje. No compite en calidad con modelos de miles de millones de parámetros, pero abre la puerta a asistentes locales verificables, deterministas y auditables en hardware de bajo coste.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con GQA (8 cabezas de consulta, 1 de clave-valor) |
| Parámetros totales | 54 millones |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantización | 2 bits y pesos ternarios; caché KV en int8 |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.bin` propietario (`antinet-codon-1.0.0-beta.1-54m-2bit.bin`, 14.488.320 bytes) |
| Capas | 20 |
| Anchura (d_model) | 576 |
| Feed-forward | 768 |
| Vocabulario | 24.576 tokens |
| Tamaño del archivo | 14,49 MB (SHA-256 `fbbbad2d501a141888368de6262d61dade60ea9e3104d7db43727937c3f10c6c`) |
| Versión | `1.0.0-beta.1` (tag `v1.0.0-beta.1`) |
| Hardware objetivo | ESP32-S3 con 16 MB de flash y 8 MB de PSRAM octal |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 20 capas con anchura 576 y dimensión de feed-forward 768. Emplea atención con múltiples cabezas de consulta compartiendo una sola cabeza de clave-valor (GQA), lo que reduce drásticamente el coste de memoria de la caché KV, almacenada en int8. El vocabulario es de 24.576 tokens y el contexto máximo de 512 tokens, coherente con las restricciones de memoria del ESP32-S3.

Los pesos están cuantizados a 2 bits, con una mezcla de pesos ternarios y de 2 bits, lo que permite que el modelo completo ocupe unos 14,5 MB. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO; esa información no está disponible. Sí se destaca una innovación operativa: el firmware verifica la firma criptográfica del modelo en la carga y en cada arranque antes de leer un solo byte, y cada respuesta incluye un registro con el SHA-256 del modelo, los recuentos de tokens, los tiempos, el contexto usado y el motivo de finalización. La inferencia es determinista: el mismo mensaje produce la misma respuesta token a token en la placa y en la compilación de host del mismo runtime.

## Capacidades

- Generación de texto conversacional en inglés, orientada a chat multi-turno dentro de una ventana de 512 tokens.
- Inferencia totalmente local en el microcontrolador, sin red ni nube.
- Ejecución determinista y reproducible, con registro de auditoría por respuesta.
- Verificación de integridad y firma criptográfica del modelo en carga y arranque.
- Streaming de respuestas a medida que se generan.
- Despliegue air-gapped por diseño.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de razonamiento explícito; no disponibles.

## Casos de uso

- Asistentes de chat air-gapped: el modelo se ejecuta en la propia placa sin conexión, adecuado para entornos donde ningún dato puede salir del dispositivo, como instalaciones industriales o laboratorios con requisitos de confidencialidad.
- Interfaces de usuario embebidas: con 2,3 a 2,5 tokens/s y primera respuesta en 3 a 5 segundos, sirve para diálogos breves de configuración o ayuda en dispositivos con pantalla y teclado conectados al ESP32-S3.
- Registro y auditoría de interacciones: cada respuesta incorpora SHA-256 del modelo, tiempos y contexto usado, lo que facilita la trazabilidad en despliegues regulados.
- Pruebas de reproducibilidad: al ser determinista entre placa y host, permite validar pipelines de firmware y comparar salidas en CI sin variabilidad estocástica.
- Educación y prototipado de IA en el borde: un modelo de 54 M parámetros en 14,5 MB es un banco de pruebas realista para enseñar cuantización extrema, GQA y gestión de memoria en microcontroladores.
- Dispositivos de bajo consumo y bajo coste: al no requerir GPU ni host, se puede integrar en productos de consumo con ESP32-S3 para tareas de texto acotadas, como menús conversacionales o ayuda contextual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo aporta métricas de velocidad en placa: 2,3 a 2,5 tokens/s y primera respuesta entre 3 y 5 segundos tras el mensaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo corre en PSRAM del microcontrolador (8 MB octal) con pesos de 14,49 MB en flash de 16 MB.
- GPU recomendadas: no aplica; el objetivo es un ESP32-S3. Existe una compilación de host del mismo runtime para pruebas, sin requisitos de GPU documentados.
- ¿Cabe en GPU de consumo? No es el caso de uso; el modelo está pensado para microcontrolador.
- Opciones de despliegue: firmware de chat de Antinet para ESP32-S3 (`micro/scripts/run-esp32s3-suite`) y herramienta de host `anet-micro-link` para cargar y conversar. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 2,3 a 2,5 tokens/s en la placa; primera respuesta en 3 a 5 segundos; respuestas en streaming.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (chat en microcontrolador con cuantización a 2 bits y contexto de 512 tokens).

## Limitaciones y advertencias

- Contexto muy limitado: 512 tokens restringen conversaciones multi-turno y documentos largos.
- Solo inglés: no se documenta soporte de otros idiomas.
- Calidad esperable de un modelo de 54 M parámetros a 2 bits: adecuado para diálogos simples, no para razonamiento complejo, código o matemáticas avanzadas.
- Riesgo de alucinación inherente a modelos pequeños; no se documentan mitigaciones específicas.
- Sesgos no documentados en la model card; no disponibles.
- Licencia Apache 2.0 permite uso comercial, pero el despliegue requiere el firmware y las claves de firma de Antinet, lo que puede condicionar la portabilidad.
- Formato de pesos propietario (`.bin`) y librería `antinet`, sin compatibilidad declarada con ecosistemas estándar como GGUF o safetensors.
- Estado beta (`1.0.0-beta.1`): la interfaz y el runtime pueden cambiar.
- El proceso de firma exige una clave de firma del sitio; sin ella no se puede cargar el modelo en la placa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Antinet/codon
- No se han encontrado en la información proporcionada otros enlaces a papers, blogs, repositorios o demos.

# litert-community/North-Mini-Code-1.0

## Resumen

North Mini Code 1.0 para LiteRT-LM es una conversión cuantizada del modelo North Mini Code 1.0 de Cohere y Cohere Labs, orientado a la generación de código, preparada para ejecutarse con LiteRT-LM, el runtime de Google para modelos de lenguaje en dispositivos locales. El paquete lo publica la organización litert-community en Hugging Face, con arquitectura de mezcla de expertos (MoE) de 30.000 millones de parámetros totales y 3.000 millones activos por token, lo que reduce el coste computacional por paso pese al tamaño del modelo.

El objetivo es ofrecer inferencia local en equipos de escritorio y portátiles con memoria unificada (Apple Silicon) sin depender de servidores remotos. El archivo de pesos ocupa 17,5 GB en formato `.litertlm` con cuantización mixta int4 y una ventana de contexto efectiva de 4.096 tokens, muy inferior a los 256K que admite el modelo original de Cohere. Soporta un modo de razonamiento (etiquetas think) activado por defecto y solo procesa texto.

Es relevante ahora por su binomio de tamaño y activación (30B/3B) para tareas de código en local: el autor reporta 110,7 tokens por segundo en un Apple M5 Max con 64 GB de memoria unificada y 18,7 GB de pico de memoria en un M4 Max con 128 GB. Al ser una conversión recién publicada (23 de diciembre de 2026), el soporte y el rendimiento en otras plataformas están todavía sin validar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) de 30.000 millones de parametros totales y 3.000 millones activos por token (no se detalla si es transformer u otra variante) |
| Parametros totales | 30.000 millones (30B) |
| Parametros activos | 3.000 millones (3B) por token |
| Longitud de contexto | 4.096 tokens en esta conversion (el modelo original de Cohere admite 256K) |
| Tipos de cuantizacion | Cuantizacion mixta int4 (archivo `North-Mini-Code-1.0_mixed_int4_ekv4096.litertlm`) |
| Idiomas soportados | No disponible (la model card no especifica idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | LiteRT-LM (`.litertlm`), compatible con LiteRT-LM 0.21.0 o superior |

## Arquitectura y entrenamiento

El modelo base es North Mini Code 1.0, desarrollado por Cohere y Cohere Labs y descrito como optimizado para generación de código. Su arquitectura es de mezcla de expertos con 30.000 millones de parámetros totales, de los que 3.000 millones están activos por token, lo que permite mantener capacidad de un modelo de 30B con un coste de inferencia cercano al de un modelo de 3B. No se ha publicado en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de alineación como RLHF o DPO.

Esta ficha corresponde a una conversión cuantizada (relación `quantized` respecto al modelo base) realizada por la comunidad litert-community para el runtime LiteRT-LM de Google. La cuantización es mixta en int4 y fija una ventana de contexto de 4.096 tokens, frente a los 256K del original. El modelo incluye un modo de razonamiento que emite texto en un canal separado (etiquetas think) antes de la respuesta final, y un preámbulo de sistema de algo más de 100 tokens que se antepone a cada prompt con instrucciones de seguridad y el nombre del modelo.

## Capacidades

- Generación de texto y de código, principal caso de uso declarado del modelo.
- Modo de razonamiento opcional mediante etiquetas think, activado por defecto y desactivable con `--no-think`.
- Conversaciones de un solo turno o multi-turno dentro del límite de 4.096 tokens, con streaming por canales separados para el razonamiento y la respuesta.
- Entrada y salida exclusivamente de texto: no soporta visión, audio ni otras modalidades.
- No se documenta soporte de tool calling, function calling ni flujos de agentes en la información disponible.
- No se documentan capacidades multilingües específicas ni idiomas soportados.
- Prefijo de sistema integrado con instrucciones de seguridad antepuesto automáticamente a cada prompt.

## Casos de uso

- **Autocompletado y generación de código en IDE local**: el modelo puede integrarse como backend de un asistente de programación ejecutado en el propio equipo a través de LiteRT-LM, sin enviar código a la nube, gracias a los 3B parámetros activos que mantienen la latencia baja.
- **Resolución de problemas cortos de programación**: la ventana de 4.096 tokens es suficiente para preguntas tipo "escribe una función que compruebe si una cadena es un palíndromo", con petición, razonamiento y respuesta completos, como muestra el ejemplo de la model card.
- **Pipelines de CI/CD con autocompletado de fragmentos**: el modelo puede generar documentación o fragmentos de código para diffs acotados en tamaño, siempre que el contexto no supere los 4.096 tokens; es adecuado por su licencia Apache 2.0 y su ejecución local.
- **Prototipado en portátiles Apple Silicon**: en desarrolladores con un Mac con 64 GB o más de memoria unificada, funciona directamente sobre la GPU con un pico de 18,7 GB, útil para experimentar con modelos de código sin infraestructura externa.
- **Análisis de código de ficheros pequeños**: resúmenes, explicaciones o refactorizaciones de funciones y clases breves encajan en la ventana de contexto, con el modo de razonamiento activado para tareas de mayor complejidad.
- **Formación y talleres offline**: al no requerir conexión a internet ni claves de API, sirve en entornos educativos para demostrar modelos MoE de 30B ejecutados localmente con cuantización int4.
- **Procesamiento por lotes en local**: generación de respuestas sobre prompts cortos en un bucle, aprovechando el throughput publicado de 110,7 tokens por segundo en un M5 Max.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

Los únicos datos numéricos de rendimiento aportados son mediciones de inferencia local:

| Metrica | Valor | Entorno |
|---|---|---|
| Velocidad de generación | 110,7 tokens por segundo | Apple M5 Max (64 GB), prompt de 1.024 tokens, respuesta de 256, contexto de 2.048, decodificación greedy |
| Memoria pico | 18,7 GB | Apple M4 Max (128 GB) con el script de ejemplo |
| Compatibilidad verificada | macOS 27.0 / 27.3.1, Python 3.14.6 / 3.14.11, LiteRT-LM 0.21.0 | Apple M4 Max y M5 Max |

En un CPU x86-64 con Linux el ejecutor solo se probó una vez y con `--no-think`: un límite de tiempo interrumpió la ejecución en mitad de una respuesta correcta. No se probaron el CPU de un Mac, GPU bajo Linux, otras máquinas ni teléfonos.

## Requisitos de hardware

- VRAM o memoria unificada estimada: alrededor de 18,7 GB de pico en el rol de ejemplo; el archivo de pesos en disco ocupa 17,5 GB.
- Cabe en GPU de consumo con al menos 24 GB de VRAM dedicada o 32-64 GB de memoria unificada en Apple Silicon, aunque la única plataforma validada oficialmente es Apple Silicon (GPU de M4 Max con 128 GB y M5 Max con 64 GB).
- GPU recomendadas: Apple M4 Max y M5 Max con 64-128 GB de memoria, únicos entornos probados. No hay pruebas documentadas en A100, H100 ni RTX 4090; en Linux solo se intentó una ejecución sobre CPU x86-64 sin éxito completo por límite de tiempo.
- Opciones de despliegue: LiteRT-LM 0.21.0 o superior (librería Python `litert-lm`), con backend GPU o CPU. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: 110,7 tokens por segundo en M5 Max con prompt de 1.024 tokens, respuesta de 256 y contexto de 2.048.
- Al agotarse los 4.096 tokens de la conversación la respuesta se detiene con `finish_reason = max_tokens` sin error.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / ejecución | Rendimiento documentado |
|---|---|---|---|---|---|
| North Mini Code 1.0 (LiteRT-LM, este paquete) | 30B totales / 3B activos | 4.096 | Apache 2.0 | `.litertlm`, runtime LiteRT-LM | 110,7 tokens/s en M5 Max |
| CohereLabs/North-Mini-Code-1.0 (modelo base) | No disponible | 256K | No disponible en la información | No disponible | No disponible |
| Otros modelos de código comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

La única comparación directa disponible es con su modelo base: este paquete reduce el contexto de 256K a 4.096 tokens y aplica cuantización mixta int4 para permitir ejecución local en LiteRT-LM, a cambio de portabilidad reducida al runtime de Google.

## Limitaciones y advertencias

- **Contexto muy recortado**: la conversación máxima es de 4.096 tokens frente a los 256K del modelo original; las tareas sobre repositorios o ficheros largos no son viables.
- **Razonamiento computa en el límite**: el modo de razonamiento está activado por defecto y cada token de razonamiento consume del total de 4.096, igual que el preámbulo de sistema de más de 100 tokens; al agotar el límite la respuesta se corta sin error.
- **Solo texto**: no procesa imágenes, audio ni código en formato multimodal.
- **Riesgo de alucinación**: como modelo de código, puede generar APIs, funciones o dependencias inexistentes; se recomienda validar el código producido.
- **Sesgos**: no se documentan los datos de entrenamiento ni sesgos conocidos; el modelo incorpora instrucciones de seguridad de Cohere en un preámbulo fijado, lo que puede sesgar las respuestas.
- **Compatibilidad de hardware no verificada**: fuera de Apple Silicon con LiteRT-LM 0.21.0, la ejecución no está probada; en CPU x86-64 Linux hubo una única prueba fallida por límite de tiempo.
- **Versión mínima del runtime**: requiere LiteRT-LM 0.21.0 o superior; no se ha probado con versiones anteriores.
- **Licencia**: Apache 2.0 permitiría uso comercial, pero no se detallan condiciones adicionales del modelo base de Cohere, por lo que conviene revisar la licencia de `CohereLabs/North-Mini-Code-1.0`.
- **Madurez del paquete**: publicación reciente con cero descargas y cero likes en Hugging Face, y la propia model card indica que las optimizaciones de velocidad siguen en desarrollo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/litert-community/North-Mini-Code-1.0
- Modelo base: https://huggingface.co/CohereLabs/North-Mini-Code-1.0
- Runtime LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM

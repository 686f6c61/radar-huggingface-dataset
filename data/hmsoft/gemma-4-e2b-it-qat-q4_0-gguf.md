# HMSOFT/gemma-4-E2B-it-qat-q4_0-gguf

## Resumen

Gemma 4 E2B it QAT q4_0 (GGUF) es una copia sin modificar del modelo publicado por Google bajo el identificador `google/gemma-4-E2B-it-qat-q4_0-gguf`. El repositorio analizado, alojado por HMSOFT, no contiene ningún entrenamiento ni ajuste propio: se limita a redistribuir el fichero `gemma-4-E2B_q4_0-it.gguf` (3.349.516.256 bytes, SHA-256 verificable) para garantizar una descarga estable en la aplicación de documentos Tessby, que ejecuta funciones de IA en el dispositivo.

El modelo pertenece a la familia Gemma 4 de Google, en su variante E2B (orientada a ejecución local), con cuantización q4_0 aplicada mediante Quantization-Aware Training (QAT) y formato GGUF para llama.cpp. El recuento de parámetros declarado en safetensors es de 4.628.569.635, aunque el peso efectivo del fichero GGUF cuantizado ronda los 3,3 GB.

Su relevancia práctica es doble: por un lado, ofrece una vía reproducible de obtener un Gemma 4 cuantizado para inferencia on-device; por otro, sirve como ejemplo de redistribución verificable mediante hash. La información pública de este repositorio concreto es mínima, por lo que varios campos técnicos se marcan como no disponibles y deben consultarse en el repositorio original de Google.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (familia Gemma 4; el repositorio no documenta la arquitectura interna) |
| Parametros totales | 4.628.569.635 (safetensors); fichero GGUF de 3.349.516.256 bytes |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | q4_0 (QAT, Quantization-Aware Training); formato GGUF para llama.cpp |
| Idiomas soportados | ko (coreano, segun la etiqueta del repositorio) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`gemma-4-E2B_q4_0-it.gguf`) |

## Arquitectura y entrenamiento

El repositorio no documenta la arquitectura interna del modelo. Por la nomenclatura de la familia (Gemma 4, variante E2B) y el uso de QAT, se trata de un transformer de Google optimizado para ejecución local, con cuantización consciente del entrenamiento a 4 bits (q4_0) para reducir la pérdida de calidad respecto a una cuantización post-entrenamiento. El autor de esta copia no ha realizado ningún proceso de entrenamiento, ajuste fino ni RLHF; se limita a replicar byte a byte el fichero original de Google.

La innovación técnica relevante aquí es el propio pipeline QAT + GGUF: permite distribuir un modelo de aproximadamente 4,6 mil millones de parámetros en un fichero de 3,3 GB ejecutable con llama.cpp en hardware de consumo. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni las técnicas de alineación empleadas, que corresponden al repositorio original de Google.

## Capacidades

- Generación de texto conversacional en coreano, según la etiqueta de idioma del repositorio.
- Ejecución on-device mediante llama.cpp, sin necesidad de GPU dedicada.
- Integración en aplicaciones de escritorio o móviles a través del formato GGUF.
- Funciones de asistencia documental: el caso declarado es la app Tessby de HMSOFT.
- Tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multimodales (visión, audio): no disponible.
- Modo thinking explícito: no disponible.

## Casos de uso

- Asistente documental en dispositivo: el modelo se integra en Tessby para resumir, buscar y responder preguntas sobre documentos locales sin enviar datos a la nube, aprovechando el tamaño reducido del GGUF (3,3 GB) y la ejecución con llama.cpp.
- Procesamiento de texto en coreano: útil para aplicaciones dirigidas a usuarios coreanohablantes que necesiten generación y compresión de texto sin conexión.
- Prototipado rápido de funciones de IA: un desarrollador puede descargar el GGUF y probar un chatbot local en minutos con llama.cpp u Ollama, sin gestionar infraestructura de servidores.
- Aplicaciones de escritorio con requisitos de privacidad: al ejecutarse localmente, evita el envío de documentos sensibles a APIs externas, lo que encaja en entornos legales, sanitarios o administrativos.
- Distribución verificable en pipelines internos: el SHA-256 publicado permite validar la integridad del fichero en scripts de CI/CD o en instaladores de aplicaciones.
- Educación y experimentación: sirve como base para comparar el rendimiento de un modelo QAT q4_0 frente a cuantizaciones post-entrenamiento en el mismo hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 3,5-4 GB para el fichero q4_0, más overhead de contexto y de la implementación de llama.cpp (cifra orientativa, no publicada por el autor).
- GPU recomendadas: no disponible. Al ser un GGUF q4_0, puede ejecutarse en CPU y en GPU de consumo.
- GPU de consumo: cabe en tarjetas con 6-8 GB de VRAM (por ejemplo, RTX 3060, RTX 4060); también puede ejecutarse íntegramente en CPU con RAM suficiente.
- Opciones de despliegue: llama.cpp es el runtime de referencia para GGUF; Ollama y otros frontends compatibles con GGUF son opciones habituales. vLLM y TGI no están orientados a GGUF de forma nativa.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Gemma 4 E2B it QAT q4_0 (este repo) | 4.628.569.635 | no disponible | GGUF q4_0 | Apache 2.0 | Copia verificable del original de Google |
| google/gemma-4-E2B-it-qat-q4_0-gguf | 4.628.569.635 (mismo fichero) | no disponible | GGUF q4_0 | Apache 2.0 | Repositorio original; fuente de esta copia |
| Otras variantes de Gemma 4 E2B | no disponible | no disponible | no disponible | Apache 2.0 (previsible) | No se dispone de datos en la información proporcionada |

## Limitaciones y advertencias

- Este repositorio es una copia sin modificar; cualquier problema de calidad, sesgo o seguridad del modelo debe atribuirse al modelo original de Google, no a HMSOFT.
- La etiqueta de idioma declara únicamente coreano (`ko`); el rendimiento en castellano no está documentado y no debería asumirse.
- La cuantización q4_0 introduce pérdida de precisión respecto al modelo en precisión completa, aunque el QAT mitiga parte del efecto.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones de fiabilidad en este repositorio.
- No hay información sobre sesgos conocidos, filtros de seguridad ni evaluaciones de toxicidad en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar el modelo card original de Google para condiciones adicionales de uso responsable.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; su mantenimiento y soporte no están garantizados.
- Antes de desplegar en producción, verificar el SHA-256 del fichero y consultar la documentación del repositorio original para contexto, límites y benchmarks.

## Enlaces

- Repositorio analizado: https://huggingface.co/HMSOFT/gemma-4-E2B-it-qat-q4_0-gguf
- Repositorio original: https://huggingface.co/google/gemma-4-E2B-it-qat-q4_0-gguf
- Revisión original citada: `675cff42a74c774d6cb76f76d8eacb49b48c9b93`
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com

# experimentalmachines/Llama-3.2-3B-Instruct-ExecuTorch

## Resumen

Llama-3.2-3B-Instruct-ExecuTorch es una exportación del modelo meta-llama/Llama-3.2-3B-Instruct (revisión `0cb88a4f764b`) al formato ExecuTorch, pensada para inferencia en dispositivo (on-device) en teléfonos Android. Lo publica el usuario experimentalmachines y se integra con la aplicación Android openweights. El objetivo no es ofrecer un modelo nuevo, sino empaquetar un modelo de 3B parámetros en ficheros `.pte` optimizados para distintos backends de hardware móvil: CPU (XNNPACK), GPU (Vulkan), NPU de Qualcomm (QNN HTP) y NPU de MediaTek (NeuroPilot).

La relevancia de esta ficha radica en que permite ejecutar un modelo de lenguaje de 3B parámetros completamente en local en un smartphone, sin conexión a la nube, con cuantización de pesos a 4 u 8 bits y ventanas de contexto que van de 2.048 a 32.768 tokens según el fichero. Los ficheros XNNPACK y Vulkan funcionan en cualquier runtime ExecuTorch 1.5.1 sobre arm64; los ficheros de NPU requieren el runner específico del fabricante.

El repositorio ocupa 91,3 GB porque incluye múltiples variantes por backend, ventana de contexto y fragmentación (los ficheros de MediaTek se dividen en chunks). Cada fichero tiene una ventana de contexto fija: el runtime reserva toda la caché KV al cargar, por lo que hay que elegir la ventana más grande que el dispositivo pueda sostener (el campo `fits_phone_budget` de cada `config.json` estima el ajuste contra un presupuesto de 5 GB).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), exportado a ExecuTorch |
| Parámetros totales | 3B (modelo base: Llama-3.2-3B-Instruct) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 2.048, 4.096, 8.192, 16.384 o 32.768 tokens según fichero (fija por fichero; MediaTek MT6989 y MT6991 limitados a 2.048 y 8.192 respectivamente) |
| Tipos de cuantización | 8da4w con GPTQ (XNNPACK y Vulkan); QNN hybrid (Qualcomm); a16w4kv8 con GPTQ y a16w8 (MediaTek) |
| Idiomas soportados | no disponible (heredados del modelo base Llama 3.2, sin detalle en la información) |
| Licencia | llama3.2 |
| Formato de pesos | `.pte` (ExecuTorch); el repo no incluye safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo subyacente es Llama-3.2-3B-Instruct, un transformer decoder-only de Meta con 3.000 millones de parámetros, ajustado por instrucciones. Esta publicación no reentrena ni modifica los pesos: exporta el modelo base a ExecuTorch aplicando cuantización post-entrenamiento. Para XNNPACK y Vulkan se usa cuantización de pesos 8da4w con GPTQ (activaciones de 8 bits, pesos de 4 bits). Para Qualcomm QNN se emplea un esquema híbrido, y para MediaTek NeuroPilot se usan variantes a16w4kv8-gptq (MT6989) y a16w8 (MT6991), con pesos de 4 u 8 bits y caché KV de 8 bits.

La innovación técnica está en el empaquetado y la portabilidad: un mismo modelo exportado a múltiples backends de aceleración móvil, con ventanas de contexto seleccionables y ficheros fragmentados en chunks para los NPU de MediaTek. El runtime ExecuTorch gestiona la memoria de forma estática: reserva toda la caché KV al cargar el fichero, lo que hace que el tamaño del fichero y la ventana elegida condicionen directamente el consumo de memoria del dispositivo. No se documentan en la información disponible detalles sobre datos de entrenamiento, número de tokens ni etapas de RLHF/DPO del modelo base.

## Capacidades

- Generación de texto conversacional e instrucciones, heredadas de Llama-3.2-3B-Instruct.
- Razonamiento básico y respuesta a preguntas en un modelo de 3B parámetros.
- Generación de código y tareas de matemáticas elementales, propias del modelo base.
- Inferencia local en dispositivo sin conexión de red.
- Ejecución en CPU arm64 (XNNPACK), GPU (Vulkan) y NPU de Qualcomm y MediaTek.
- Soporte de ventanas de contexto largas (hasta 32.768 tokens en XNNPACK y Vulkan).
- No se documenta en la información disponible soporte explícito de tool calling, agentes, visión ni audio para esta exportación.

## Casos de uso

- Asistente conversacional offline en Android: la app openweights carga el fichero XNNPACK de 2k (2,21 GB) y ofrece respuestas sin conexión en cualquier teléfono arm64, útil en entornos sin cobertura.
- Procesamiento de documentos largos en el dispositivo: con el fichero Vulkan de 32k (2,97 GB) se pueden resumir o consultar textos extensos manteniendo el contexto completo en memoria.
- Aceleración en smartphones de gama alta: los ficheros QNN para Snapdragon 8 Elite (SM8750) delegan la inferencia en la NPU HTP, reduciendo consumo y latencia frente a CPU.
- Despliegue en dispositivos MediaTek: los ficheros NeuroPilot para Dimensity 9300 y 9400 permiten usar la NPU del fabricante con modelos fragmentados en chunks de 0,35 a 0,84 GB.
- Prototipado de aplicaciones móviles con IA: desarrolladores que integran ExecuTorch 1.5.1 pueden validar pipelines de generación de texto en hardware real antes de pasar a producción.
- Privacidad de datos: al ejecutarse íntegramente en el dispositivo, los prompts y respuestas no salen del teléfono, adecuado para aplicaciones sensibles como notas personales o asistencia médica informativa.
- Evaluación comparativa de backends: investigadores pueden medir el rendimiento de XNNPACK, Vulkan, QNN y NeuroPilot sobre el mismo modelo y distintas ventanas de contexto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo indica que las pruebas de humo (smoke test) de los ficheros XNNPACK pasaron generando la respuesta "Paris"; los ficheros Vulkan, QNN y MediaTek solo fueron verificados estructuralmente, sin runtime de NPU en el host de exportación.

## Requisitos de hardware

- VRAM/RAM estimada: los ficheros XNNPACK ocupan entre 2,21 y 2,24 GB; los Vulkan entre 2,82 y 2,97 GB; los QNN entre 2,80 y 2,84 GB; los MediaTek se reparten en chunks de 0,35 a 0,84 GB.
- Presupuesto de memoria: el campo `fits_phone_budget` de cada `config.json` estima el ajuste contra un presupuesto de 5 GB.
- GPU/dispositivos recomendados: Snapdragon 8 Elite (SM8750) para QNN HTP; Dimensity 9300 (MT6989) y Dimensity 9400 (MT6991) para NeuroPilot; cualquier arm64 con Vulkan para la variante GPU.
- Consumer GPU de escritorio: no aplica; el formato `.pte` está orientado a dispositivos móviles, no a GPU de sobremesa.
- Opciones de despliegue: runtime ExecuTorch 1.5.1 (XNNPACK y Vulkan), runner específico de Qualcomm para QNN y runner de MediaTek NeuroPilot para los ficheros MTK; app Android openweights.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.2-3B-Instruct-ExecuTorch | 3B | 2k–32k (según fichero) | `.pte` (ExecuTorch) | llama3.2 | Hugging Face, orientado a Android |
| meta-llama/Llama-3.2-3B-Instruct | 3B | 128k (modelo original) | safetensors | llama3.2 | Hugging Face |
| Exportaciones GGUF de Llama-3.2-3B-Instruct | 3B | según cuantización | GGUF | llama3.2 | Hugging Face, orientado a llama.cpp/Ollama |

La diferencia principal frente al modelo base es el formato y el público objetivo: esta exportación sacrifica flexibilidad (ventana fija por fichero, backend concreto) a cambio de ejecución eficiente en móvil. Frente a las exportaciones GGUF, está pensada para Android con aceleración NPU/GPU, no para escritorio.

## Limitaciones y advertencias

- Modelo de 3B parámetros: capacidad de razonamiento y conocimiento limitada frente a modelos mayores; riesgo de alucinación en preguntas factuales.
- La ventana de contexto es fija por fichero; no se puede ampliar en tiempo de ejecución y el runtime reserva toda la caché KV al cargar.
- Los ficheros de NPU solo se probaron estructuralmente, no ejecutados en hardware real durante la exportación; la validación funcional queda pendiente.
- Los ficheros MediaTek MT6991 solo cubren 2.048 tokens en la información disponible, pese a que la tabla menciona hasta 8k para esa familia.
- Licencia llama3.2: uso comercial sujeto a los términos de la licencia de Meta, incluidos requisitos de atribución y restricciones de uso.
- Idiomas soportados no documentados en esta publicación; conviene verificar el comportamiento multilingüe del modelo base antes de producción.
- El repositorio de 91,3 GB requiere descargar solo la variante necesaria, no el conjunto completo.
- No se documentan sesgos específicos de esta exportación; aplican los del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/experimentalmachines/Llama-3.2-3B-Instruct-ExecuTorch
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- App openweights: https://github.com/alpharomercoma/openweights

# Kelsey1217/Krea-2-Turbo-NPU

## Resumen

Krea-2-Turbo-NPU es un paquete de pesos convertidos del modelo de generación de texto a imagen Krea-2-Turbo, adaptado para ejecutarse en la unidad de procesamiento neuronal (NPU) XDNA 2 de los procesadores AMD Ryzen AI. Lo publica el usuario Kelsey1217 dentro del ecosistema VigenFlow, un entorno de inferencia que permite ejecutar modelos de difusión en hardware NPU de consumo en lugar de depender exclusivamente de GPU. No se trata de un modelo entrenado desde cero, sino de una conversión de los pesos originales de krea/Krea-2-Turbo (commit 98e0fe1) a un formato empaquetado propio denominado vgf-npu-weights-1.

El modelo base es un modelo de difusión de texto a imagen de aproximadamente 20.300 millones de parámetros según los metadatos del Hub, con un tamaño de repositorio de 20,3 GB. La conversión mantiene las proyecciones gate y up separadas (excluye las 28 ponderaciones fusionadas opcionales ff_gate_up) para que la NPU realice las proyecciones y la CPU calcule la activación SwiGLU. El paquete contiene 974 archivos de modelo, tokenizador y soporte, más LICENSE.pdf, Notice y prepare_manifest.json, distribuidos en cuatro shards safetensors de 18,9 GiB.

Su relevancia actual radica en que demuestra la viabilidad de ejecutar un modelo de difusión de gran tamaño en un portátil con Ryzen AI 9 HX 370: la generación de una imagen de 1024×1024 en 8 pasos de denoising tarda aproximadamente 50 segundos con pesos BFP16 y 512 tokens de texto. Es una alternativa al despliegue tradicional en GPU para entornos con recursos limitados o sin acelerador dedicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusión texto a imagen (base Krea-2-Turbo), conversión para NPU XDNA 2 |
| Parametros totales | 20.304.043.198 (según metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (máximo reportado: 512 tokens de texto en la prueba de rendimiento) |
| Tipos de cuantizacion | Pesos BFP16; paquete en formato de bytes U8 empaquetados (vgf-npu-weights-1) |
| Idiomas soportados | No disponible (prompts en inglés en los ejemplos de la model card) |
| Licencia | Krea 2 Community License Agreement v.1 (22 de junio de 2026), más Krea Acceptable Use Policy |
| Formato de pesos | Cuatro shards safetensors empaquetados (18,9 GiB) + model.safetensors.index.json; no es un checkpoint Diffusers ni PyTorch |

## Arquitectura y entrenamiento

El modelo base Krea-2-Turbo es un modelo de difusión para generación de imágenes condicionada por texto. La conversión a NPU conserva la estructura del pipeline en tres componentes desplegados: text_encoder (con archivos de tokenizador), denoising (con proyecciones gate y up separadas y SwiGLU calculado en CPU) y vae_decoder. El formato de empaquetado vgf-npu-weights-1 almacena entradas como vectores planos de bytes U8 nombrados por su ruta relativa de archivo; al desempaquetar se restauran los archivos convertidos originales, no un checkpoint estándar.

No se dispone de información sobre el dataset de entrenamiento del modelo base (número de tokens, composición, uso de RLHF o DPO) en la información proporcionada. La innovación técnica destacable de esta publicación es la propia conversión: separar las proyecciones para repartir el cómputo entre NPU (proyecciones) y CPU (SwiGLU), excluir las ponderaciones fusionadas opcionales y empaquetar todo en un formato verificable byte a byte contra los pesos fuente durante el desempaquetado. El paquete incluye un desempaquetador en Python de biblioteca estándar que no requiere PyTorch y que exige aceptación explícita de la licencia antes de restaurar archivos.

## Capacidades

- Generación de imágenes a partir de descripciones textuales (text-to-image) en resolución de 1024×1024.
- Generación rápida con pocos pasos de denoising: 8 pasos en la configuración reportada.
- Ejecución en hardware NPU de consumo (AMD Ryzen AI 9 HX 370, XDNA 2) combinando CPU y NPU.
- Control de semilla para reproducibilidad (parámetro --seed en la interfaz de VigenFlow).
- Ajuste del número de pasos de denoising (parámetro --steps).
- Flujo de instalación y desempaquetado con verificación de integridad byte a byte.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión de entrada, audio ni modo thinking; es exclusivamente un modelo de generación de imágenes.

## Casos de uso

- Generación de ilustraciones en portátiles con Ryzen AI: un desarrollador puede producir imágenes de 1024×1024 en aproximadamente 50 segundos sin GPU dedicada, usando la NPU integrada del procesador y el runtime VigenFlow.
- Prototipado rápido de conceptos visuales: con 8 pasos de denoising y control de semilla, se pueden iterar variaciones de un prompt de forma ágil para explorar direcciones creativas antes de pasar a un pipeline de mayor calidad.
- Creación de recursos para documentación técnica: generar diagramas conceptuales, fondos o ilustraciones de apoyo para manuales y presentaciones directamente en el equipo de desarrollo.
- Pruebas de integración en pipelines locales: el paquete permite validar flujos de texto a imagen en entornos sin acceso a servicios en la nube, útil para equipos con requisitos de privacidad o conectividad limitada.
- Evaluación de hardware NPU para equipos de I+D: sirve como banco de pruebas para medir latencia y viabilidad de modelos de difusión de ~20.000 millones de parámetros en plataformas AMD Ryzen AI.
- Demostraciones y formación: ejecutar generación de imágenes en vivo en un portátil durante talleres o clases, sin necesidad de infraestructura de GPU.
- Desarrollo de aplicaciones de escritorio con generación de imágenes integrada: el runtime VigenFlow y el formato empaquetado permiten distribuir pesos y ejecutar inferencia local dentro de una aplicación Windows.

## Benchmarks y rendimiento

Los únicos datos de rendimiento publicados en la información disponible son los reportados por VigenFlow para una imagen de 1024×1024 en un AMD Ryzen AI 9 HX 370 con inferencia CPU + NPU XDNA 2, pesos BFP16 y 512 tokens de texto:

| Tarea | ID de modelo VigenFlow | Pasos de denoising | Tiempo de inferencia aproximado |
|---|---|---:|---:|
| Texto a imagen | krea2-turbo | 8 | ~50 s |

Estos tiempos corresponden únicamente a la etapa de inferencia y excluyen la carga del modelo, el arranque y apagado del proceso, la espera en cola y la transferencia de red; la solicitud completa tarda más. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, y al tratarse de un modelo de imagen esos benchmarks no serían aplicables.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el sentido tradicional; el modelo se ejecuta en NPU + CPU. El paquete de pesos ocupa 18,9 GiB en disco y el repositorio completo 20,3 GB.
- Hardware objetivo: AMD Ryzen AI 9 HX 370 con NPU XDNA 2; la model card indica que el host actual y los bundles soportan generación a 1024×1024.
- GPU recomendadas: no disponibles para esta conversión; el paquete está diseñado específicamente para NPU AMD, no para GPU.
- ¿Cabe en GPU de consumo? No es el propósito de este paquete; requiere el runtime VigenFlow y binarios NPU específicos.
- Opciones de despliegue: VigenFlow (repositorio jia1217/vigenflow), con los binarios NPU correspondientes en el directorio build/ o suministrados con -n. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este formato.
- Latencia y throughput: ~50 segundos por imagen de 1024×1024 con 8 pasos y 512 tokens de texto en Ryzen AI 9 HX 370; no se reporta throughput para lotes.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones comparables de otros paquetes NPU de la misma categoría en la información proporcionada. La model card menciona que el formato vgf-npu-weights-1 se usa también en los paquetes de FLUX y Z-Image dentro de Kelsey1217/vigenflow-npu-weights, pero no se aportan cifras de parámetros, contexto ni rendimiento de esos paquetes que permitan una comparación rigurosa.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Krea-2-Turbo-NPU | ~20.300 M | No disponible (512 tokens en prueba) | Krea 2 Community License v.1 | Hugging Face, acceso con gate |
| Paquetes FLUX (VigenFlow) | No disponible | No disponible | No disponible | Hugging Face (vigenflow-npu-weights) |
| Paquetes Z-Image (VigenFlow) | No disponible | No disponible | No disponible | Hugging Face (vigenflow-npu-weights) |

## Limitaciones y advertencias

- Licencia restrictiva: uso comercial permitido solo por debajo de un umbral de 1 millón de dólares de ingresos anuales a nivel de empresa, incluidas entidades afiliadas; por encima se requiere una licencia empresarial de Krea. La licencia completa prevalece sobre el resumen.
- El paquete no es un producto oficial de Krea ni está respaldado por Krea; la licencia Apache 2.0 de otros paquetes de VigenFlow no relicencia estos pesos.
- Requiere aceptar la licencia y la política de uso aceptable antes de descargar, desempaquetar o usar; el desempaquetador exige escribir "I agree" o pasar --accept-krea-license.
- Dependencia de hardware y software muy específicos: solo funciona con el host krea2_npu de VigenFlow y binarios NPU correspondientes; no es portable a Diffusers, PyTorch estándar ni GPU convencionales.
- El paquete no incluye los binarios NPU; deben obtenerse por separado en build/ o mediante -n.
- Solo se documenta generación a 1024×1024; no se indica soporte de otras resoluciones, edición de imágenes por prompt ni otras tareas.
- No se dispone de información sobre sesgos, riesgo de alucinación visual, limitaciones idiomáticas ni calidad de generación con prompts en castellano.
- Los tiempos de inferencia son aproximados y varían con el prompt, la versión del runtime y la configuración del sistema; no incluyen carga de modelo ni transferencia.
- El repositorio tiene 15 descargas y 0 likes en el momento de la consulta, lo que indica una validación comunitaria muy limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Kelsey1217/Krea-2-Turbo-NPU
- Modelo base: https://huggingface.co/krea/Krea-2-Turbo
- Repositorio VigenFlow: https://github.com/jia1217/vigenflow
- Guía de instalación: https://github.com/jia1217/vigenflow#-quick-install
- Última release: https://github.com/jia1217/vigenflow/releases/latest
- Tabla de rendimiento de VigenFlow: https://github.com/jia1217/vigenflow/blob/e3f18d5c8020ecd5d5f9c591006d26f6f4a23199/README.md#-supported-models
- Paquetes NPU de VigenFlow: https://huggingface.co/Kelsey1217/vigenflow-npu-weights
- Licencia Krea 2: https://www.krea.ai/krea-2-licensing
- Política de uso aceptable de Krea 2: https://www.krea.ai/krea-2-use-policy
- PDF de la licencia: https://huggingface.co/Kelsey1217/Krea-2-Turbo-NPU-BFP16/resolve/main/LICENSE.pdf

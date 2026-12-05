# masahiroid/Sico-GUI-0.8B-4bit-mlx

## Resumen

Sico-GUI-0.8B-4bit-mlx es una conversión no oficial al formato MLX de 4 bits (group size 64) del modelo microsoft/Sico-GUI-0.8B, publicada por el usuario masahiroid. Se trata de una cuantización pensada específicamente para Macs con Apple Silicon de 16 GB de memoria unificada, de los cuales aproximadamente 8 GB quedan disponibles para la GPU. El modelo base lo desarrolla Microsoft y está orientado a tareas de interfaz gráfica (GUI), con pipeline image-text-to-text.

El artefacto pesa 0,4 GB en el repositorio y contiene 752.393.024 parámetros reales según los safetensors, aunque la model card declara 0,85B. La arquitectura indicada en los tags es qwen3_5, lo que sugiere una base derivada de la familia Qwen 3.5, si bien no se detalla en la información disponible la composición exacta del entrenamiento ni el contexto máximo.

Su relevancia es acotada: es una conversión de conveniencia para ejecutar un modelo pequeño de comprensión de GUI en hardware de consumo Apple, no una propuesta nueva de modelo. La licencia MIT del modelo base se mantiene, lo que facilita su uso comercial, aunque al ser una conversión no oficial conviene verificar el comportamiento frente al original.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | qwen3_5 (según tags); detalles no disponibles |
| Parámetros totales | 752.393.024 (safetensors); la model card declara 0,85B |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 4 bits, group size 64 (MLX) |
| Idiomas soportados | inglés (en), japonés (ja) |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base más allá del tag qwen3_5, que apunta a un transformer derivado de la familia Qwen 3.5. El pipeline declarado es image-text-to-text, lo que implica un codificador visual acoplado a un decodificador de lenguaje, orientado a la comprensión de capturas de pantalla e interfaces. No se especifican el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO.

La innovación técnica de este artefacto concreto es la cuantización a 4 bits con group size 64 mediante MLX, que reduce el peso a 0,4 GB y permite ejecutarlo en Macs de 16 GB. El autor indica que la plantilla de chat es idéntica a la del modelo fuente y que se realizaron comprobaciones de seguridad con la herramienta model-audit-lite (verificación de pesos en formato pickle, código empaquetado, sumas SHA-256 y sondas de seguridad en japonés).

## Capacidades

- Comprensión de imágenes e interfaces: pipeline image-text-to-text, pensado para interpretar capturas de pantalla y elementos de GUI.
- Generación de texto conversacional en inglés y japonés.
- Conversación multi-turno mediante plantilla de chat compatible con el modelo base.
- Ejecución local en Apple Silicon a través de la librería MLX.
- No se documenta soporte de tool calling ni function calling en la información disponible.
- No se documenta modo thinking, audio ni otras capacidades especiales.
- No se detallan capacidades de razonamiento matemático o generación de código.

## Casos de uso

- Automatización de pruebas de interfaz: el modelo puede interpretar capturas de pantalla de una aplicación y describir o localizar elementos, integrándose en pipelines de QA que verifiquen que la UI renderiza correctamente.
- Asistentes de accesibilidad en macOS: dado su tamaño reducido y su ejecución local con MLX, puede describir el contenido de una ventana o captura a usuarios con discapacidad visual sin enviar datos a la nube.
- Agentes de escritorio ligeros: combinado con herramientas de automatización de macOS, puede analizar el estado visual de una pantalla y decidir el siguiente paso en un flujo guiado.
- Prototipado rápido en portátiles Apple: sirve para validar ideas de comprensión de GUI en un Mac de 16 GB antes de escalar a modelos mayores o a infraestructura con GPU.
- Soporte bilingüe inglés-japonés en local: útil para equipos que necesitan procesar interfaces o documentación en japonés sin depender de servicios externos.
- Extracción de información de capturas: puede transcribir y describir el contenido de pantallas para generar documentación o registros de soporte a partir de imágenes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria: el autor indica que está dimensionado para Macs de 16 GB, con unos 8 GB utilizables por la GPU; el repo ocupa 0,4 GB.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y superiores) con al menos 16 GB de memoria unificada.
- GPU de consumo: no está pensado para GPU NVIDIA; la conversión es específica de MLX.
- Despliegue: mlx-lm (comando `mlx_lm.generate` o API Python `mlx_lm.load` y `generate`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sico-GUI-0.8B-4bit-mlx | 752M (declarado 0,85B) | no disponible | safetensors MLX 4-bit | MIT | Hugging Face |
| microsoft/Sico-GUI-0.8B (base) | 0,85B | no disponible | safetensors | MIT | Hugging Face |
| Alternativas de comprensión GUI de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Conversión no oficial: no está respaldada por Microsoft; el comportamiento puede diferir del modelo base.
- Cuantización agresiva a 4 bits: puede degradar la precisión en tareas de comprensión visual fina respecto al original.
- Idiomas limitados a inglés y japonés; no se garantiza un rendimiento adecuado en castellano.
- Riesgo de alucinación inherente a modelos pequeños de 0,8B, especialmente en descripciones de imágenes.
- No se documentan sesgos conocidos ni evaluaciones de seguridad más allá de las sondas en japonés del autor.
- Uso comercial permitido por la licencia MIT, pero al ser una conversión conviene revisar los términos del modelo base.
- Plataforma restringida a Apple Silicon con MLX; no es directamente portable a otros entornos sin reconversión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/masahiroid/Sico-GUI-0.8B-4bit-mlx
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-0.8B
- Herramienta de auditoría: https://github.com/masahiroid/model-audit-lite
- README en japonés: README.ja.md (dentro del repositorio)
- Informe de seguridad: SECURITY.md y audit/report.md (dentro del repositorio)

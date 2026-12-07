# eloperadorcosmico/GEMMA4-26b-mxfp4-IT-AB-QD.gguf

## Resumen

Esta ficha describe una compilación GGUF personalizada del modelo `google/gemma-4-26B-A4B-it`, publicada por el usuario eloperadorcosmico bajo licencia Apache 2.0. Se trata de un modelo de arquitectura Mixture-of-Experts (MoE) con 25.233.142.046 parámetros totales (unos 25,2 mil millones) que activa entre 3.800 y 4.000 millones de parámetros por token, según indica la model card. La variante ha sido modificada de tres formas: se han eliminado los proyectores multimodales para dejarla como modelo exclusivamente de texto, se ha "abliterado" para reducir los rechazos automáticos y se ha empaquetado con una cuantización dinámica híbrida que combina MXFP4 en los expertos con Q8_0/BF16 en atención, router y embeddings.

El objetivo declarado es permitir la ejecución de un MoE de 26B en GPUs de consumo mediante rotación dinámica de expertos: el tronco de atención, el enrutador y los embeddings permanecen en VRAM mientras los bloques FFN de expertos se descargan y rotan desde RAM del sistema. Está pensado para `llama.cpp` y motores compatibles con kernels CUDA y CPU.

Es relevante para desarrolladores que quieran evaluar modelos MoE de gran tamaño en hardware modesto (desde 6 GB de VRAM) y para quienes necesiten una variante sin componentes multimodales ni filtros de rechazo. La información disponible procede únicamente de la model card y los metadatos de Hugging Face; no hay benchmarks publicados ni documentación adicional del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) transformer, derivada de google/gemma-4-26B-A4B-it |
| Parametros totales | 25.233.142.046 (25,2B) |
| Parametros activos | 3,8B–4B por token (según model card) |
| Longitud de contexto | Hasta 32.768 tokens en los ejemplos de la model card (16.384 en modo rotación) |
| Tipos de cuantizacion | Dinámica híbrida: MXFP4 en expertos FFN, Q8_0/BF16 en atención, router y embeddings |
| Idiomas soportados | Español (es), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo gemma4-26b-mxfp4-IT-AB-QD.gguf, ~14,7 GB) |

## Arquitectura y entrenamiento

La arquitectura es un transformer Mixture-of-Experts heredado de `google/gemma-4-26B-A4B-it`, con 25,2B parámetros totales y activación de 3,8B–4B por token. La model card no aporta detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO; esa información no está disponible en la documentación proporcionada. El autor tampoco documenta el proceso de entrenamiento original, que corresponde a Google.

Las modificaciones introducidas por el autor son tres. Primero, la eliminación de los tensores de visión y audio (`mmproj`), convirtiendo el modelo en estrictamente de texto. Segundo, la abliteración mediante proyección de activaciones (activation steering) para neutralizar direcciones ortogonales de rechazo. Tercero, una cuantización dinámica que preserva atención, router y embeddings en Q8_0/BF16 mientras reduce los expertos FFN a MXFP4 (Microscaling FP4 de 4 bits). Esta combinación busca mantener estable el enrutamiento de expertos y reducir el peso por experto para facilitar la rotación CPU↔GPU. El diseño está optimizado para `llama.cpp` con Flash Attention (`-fa`), descarga selectiva por expresión regular (`-ot`) y ejecución híbrida.

## Capacidades

- Generación de texto conversacional en español e inglés.
- Razonamiento multi-paso y redacción, según la model card tras la abliteración.
- Generación y análisis de código y tareas de análisis complejo (mencionados como objetivo del modelo de texto).
- Ejecución en modo solo texto: no conserva capacidades de visión ni audio.
- Compatibilidad con tool calling y function calling: no documentada en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado explícitamente más allá de la mención al razonamiento.
- Capacidades multilingües limitadas a español e inglés según los tags.
- Modo "thinking": no disponible en la información proporcionada.
- Ejecución híbrida GPU/CPU con rotación de expertos, orientada a hardware de consumo.

## Casos de uso

- Asistente conversacional bilingüe en español e inglés: el modelo puede gestionar diálogos multi-turno con hasta 32.768 tokens de contexto en configuraciones con suficiente VRAM, lo que permite mantener historiales largos sin truncar.
- Despliegue en estaciones de trabajo con GPU de 6–16 GB: mediante rotación de expertos (`-ot "\.ffn_.*_exps\.=CPU"`) se puede servir un MoE de 26B manteniendo el tronco en VRAM y rotando expertos desde RAM, algo inviable con un modelo denso de ese tamaño.
- Servicio local de generación de texto vía `llama-server`: el ejemplo con `--port 8080` permite exponer una API compatible con endpoints para integrarla en aplicaciones internas.
- Análisis de documentos largos en español: con contexto de 32.768 tokens y capacidades de redacción, es adecuado para resumir o extraer información de contratos, informes o artículos extensos.
- Prototipado de agentes y pipelines de razonamiento: la variante abliterada reduce rechazos automáticos en tareas de análisis, lo que puede simplificar flujos de evaluación internos (con las advertencias de la sección de limitaciones).
- Investigación sobre cuantización y offloading de MoE: el modelo sirve como banco de pruebas para medir el impacto de MXFP4 en expertos y de la rotación dinámica en latencia y calidad.
- Entornos sin requisitos multimodales: al eliminar los proyectores de visión y audio, libera VRAM que se dedica íntegramente a texto, útil en servidores donde solo se necesita procesamiento lingüístico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: desde 6 GB en modo rotación de expertos (tronco en GPU, expertos en RAM del sistema); 12–16 GB en modo híbrido parcial; 24 GB o más para carga completa en GPU.
- El archivo GGUF pesa aproximadamente 14,7 GB, por lo que la carga completa requiere al menos esa cantidad de memoria entre VRAM y RAM.
- GPUs recomendadas: no se especifican modelos concretos; la model card habla de rangos de VRAM (6–16 GB y 24 GB+), lo que incluye tarjetas de consumo como las de la familia RTX x060/x070/x080 y profesionales tipo A100/H100 para carga completa.
- Cabe en GPU de consumo en modo rotación o híbrido; la carga completa de 24 GB+ queda fuera de la mayoría de tarjetas de consumo de gama media.
- Opciones de despliegue: `llama.cpp` (`llama-cli`, `llama-server`) con soporte de Flash Attention, descarga selectiva por regex (`-ot`) y kernels CUDA/CPU. No se documenta compatibilidad con vLLM, TGI, Ollama u otros motores.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| GEMMA4-26b-mxfp4-IT-AB-QD (esta ficha) | 25,2B | 3,8B–4B | hasta 32.768 | Apache 2.0 | GGUF | Solo texto, abliterado, MXFP4, rotación de expertos |
| google/gemma-4-26B-A4B-it | 25,2B | 3,8B–4B | no disponible | Apache 2.0 | safetensors | Modelo base multimodal original de Google |
| Alternativas MoE de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables en la información proporcionada |

Los datos de rendimiento comparativo no están disponibles; la comparación se limita a parámetros, formato y licencia.

## Limitaciones y advertencias

- La abliteración elimina direcciones de rechazo mediante activation steering; esto puede aumentar la probabilidad de respuestas a solicitudes que el modelo base rechazaría, con implicaciones éticas y de seguridad en producción.
- Riesgo de alucinación inherente a los modelos de lenguaje; no hay evaluaciones publicadas que cuantifiquen este riesgo en esta variante.
- Idiomas soportados limitados a español e inglés según los tags; el rendimiento en otros idiomas no está documentado.
- La eliminación de los proyectores multimodales implica pérdida total de capacidades de visión y audio respecto al modelo base.
- El modelo no ha sido validado con benchmarks publicados por el autor; la calidad tras la cuantización MXFP4 y la abliteración no está cuantificada.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar los términos del modelo base de Google y las implicaciones del proceso de abliteración.
- El despliegue depende de `llama.cpp` y de la rotación de expertos; el rendimiento en modo offloading puede degradarse por el ancho de banda PCIe y la RAM del sistema.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en producción ni validación por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/eloperadorcosmico/GEMMA4-26b-mxfp4-IT-AB-QD.gguf
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Repositorio de llama.cpp (motor de inferencia recomendado): https://github.com/ggerganov/llama.cpp
- No se han encontrado papers, blogs, repositorios o demos adicionales en la información proporcionada.

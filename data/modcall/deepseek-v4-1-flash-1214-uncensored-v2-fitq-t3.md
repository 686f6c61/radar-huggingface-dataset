# Modcall/DeepSeek-V4.1-Flash-1214-UNCENSORED-V2-FITQ-t3

## Resumen

DeepSeek-V4.1-Flash-1214-UNCENSORED-V2-FITQ-t3 es una derivación cuantizada y podada del modelo `dealignai/DeepSeek-V4.1-Flash-1214-UNCENSORED`, publicada por el usuario Modcall el 25 de diciembre de 2026. Se trata de un modelo de arquitectura Mixture of Experts (MoE) de la familia DeepSeek V4.1 Flash, con capacidades declaradas de visión, razonamiento, tool calling y uso agéntico, y con un ajuste orientado a eliminar restricciones de contenido (uncensored). El repositorio ocupa 154,2 GB en formato safetensors.

La variante FITQ-t3 combina poda (tags `pruned` y `reap`), cuantización de precisión mixta con bloques MXFP4 (`mxfp4`, `mixed-precision`) y un ajuste orientado a GPUs de arquitectura sm80 (A100) en lugar de las sm90 (H100) que suelen requerir los kernels FP8 nativos. También se etiqueta como `fp8` y `dspark`, lo que sugiere compatibilidad con formatos y kernels específicos de DeepSeek.

Es relevante para desarrolladores que trabajan con modelos MoE de gran tamaño y necesitan ejecutarlos en hardware Ampere o con menor huella de VRAM que la versión original. El acceso está restringido (gated) y la licencia es `dealignai-community-v0.3`, no estándar, por lo que su uso comercial debe revisarse antes de desplegarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), familia DeepSeek V4.1/FLASH (`deepseek_v41`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 con precision mixta (FITQ); etiquetado tambien como fp8; ajuste para sm80 |
| Idiomas soportados | Ingles (en), coreano (ko), chino (zh) |
| Licencia | dealignai-community-v0.3 (acceso restringido / gated) |
| Formato de pesos | safetensors (repo de 154,2 GB) |

## Arquitectura y entrenamiento

El modelo es una variante cuantizada del base `dealignai/DeepSeek-V4.1-Flash-1214-UNCENSORED`, que a su vez deriva de la línea DeepSeek V4.1 Flash. La arquitectura es MoE según los tags del repositorio, aunque no se publican detalles sobre número de expertos, dimensión oculta ni configuración de capas. La denominación FITQ-t3 junto con los tags `pruned`, `reap`, `mxfp4` y `mixed-precision` indica un proceso de poda selectiva de expertos o pesos seguido de cuantización mixta en bloques de 4 bits (MXFP4) para reducir el peso total manteniendo los parámetros más sensibles en mayor precisión.

El ajuste `sm80` apunta a que los kernels de cuantización están optimizados para GPUs Ampere (A100, RTX 30xx) en vez de hacerlo exclusivamente para FP8 nativo en Hopper. No se ha publicado información sobre volumen de tokens de entrenamiento, composición del dataset, técnicas de alineamiento (RLHF/DPO) ni metodología de cuantización más allá de los tags. La etiqueta `uncensored` proviene del modelo base, que eliminó filtros y restricciones de contenido mediante un proceso de "de-alineamiento" no especificado.

## Capacidades

- Generación de texto conversacional en inglés, coreano y chino.
- Razonamiento multi-paso (`reasoning`) y modo agéntico (`agentic`).
- Soporte de tool calling y function calling declarado en los tags.
- Procesamiento multimodal con soporte de visión (`vision`).
- Capacidades de razonamiento incremental integradas en el modelo base.
- Ejecución con cuantización MXFP4 en GPUs sm80, lo que amplía el hardware compatible frente a variantes FP8 puras.
- Variante sin censura (uncensored), pensada para evitar rechazos en tareas de redacción sensible.

## Casos de uso

- Atención al cliente automatizada: el modelo admite conversación multi-turno y tool calling, por lo que puede consultarse integrado con APIs de CRM o pasarela de ticketing sin necesidad de reentrenamiento.
- Agentes autónomos de automatización de tareas: la combinación de reasoning y tool calling permite construir flujos multi-paso con llamadas a herramientas (búsqueda, cálculo, ejecución de código) en dominios técnicos.
- Generación de código y revisión en pipelines CI/CD: admite function calling, lo que facilita integrarlo como componente de análisis estático o generación de parches en entornos controlados.
- Análisis de imágenes asistido: al declarar visión, puede usarse para extracción de información de capturas, diagramas técnicos o documentos escaneados junto con texto.
- Investigación sobre comportamiento de modelos sin restricciones: etiquetado `uncensored`, útil para estudiar sesgos, red teaming y evaluación de alineamiento en entornos de laboratorio.
- Procesamiento multilingüe en inglés, coreano y chino: escenarios de localización de contenidos, soporte bilingüe y traducción asistida en esos tres idiomas.
- Experimentación en GPUs Ampere: al estar ajustado a sm80 y con cuantización MXFP4, permite desplegar un MoE grande en clústeres A100 sin requerir H100.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Tamaño del repositorio: 154,2 GB en safetensors, lo que orienta sobre la huella de pesos completa; la VRAM real dependerá del runtime de cuantización cargado.
- La cuantización MXFP4 está orientada a GPUs sm80 (Ampere): A100 40/80 GB, RTX 30xx y RTX 4090 (que es sm89 y suele funcionar con kernels compatibles), si bien la distribución en memoria dependerá de cómo se reparta el MoE.
- Por tamaño del repo, no cabe en GPUs de consumo individuales salvo con carga parcial o descarga de pesos al host; se recomienda clúster de al menos 2-4 A100 80 GB o equivalente para inferencia cómoda (estimación no confirmada por el autor).
- Opciones de despliegue habituales para safetensors y MoE: vLLM, SGLang y TensorRT-LLM; llama.cpp/Ollama dependerían de que existan conversiones GGUF adicionales, no confirmadas en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Contexto | Licencia | Acceso | Notas |
|---|---|---|---|---|---|
| Modcall/DeepSeek-V4.1-Flash-1214-UNCENSORED-V2-FITQ-t3 | MoE DeepSeek V4.1 Flash, MXFP4/FITQ, sm80 | no disponible | dealignai-community-v0.3 | Gated | Poda + cuantizacion, orientado a sm80 |
| dealignai/DeepSeek-V4.1-Flash-1214-UNCENSORED | MoE DeepSeek V4.1 Flash | no disponible | no disponible en la informacion | no disponible | Modelo base sin cuantizacion FITQ |
| DeepSeek V4.1 Flash (original) | MoE DeepSeek V4.1 Flash | no disponible | no disponible en la informacion | no disponible | Familia original; FP8 nativo presumiblemente |

No se dispone de datos de benchmarks ni de especificaciones completas de los modelos comparados, por lo que la comparación cuantitativa no está disponible.

## Limitaciones y advertencias

- Modelo etiquetado como `uncensored`: ha eliminado filtros de seguridad mediante un proceso no documentado. No debe desplegarse en entornos de cara al público sin una capa adicional de moderación.
- Alto riesgo de sesgo y de generar contenido sensible por el proceso de des-alineamiento del modelo base.
- Riesgo de alucinación estándar en modelos conversacionales; la ausencia de benchmarks publicados impide verificar precisión en tareas concretas.
- Contexto: valor no disponible; no debe asumirse una ventana larga sin verificarlo en la configuración del runtime.
- Idiomas oficialmente soportados limitados a en, ko y zh; el español no está listado entre los idiomas declarados.
- Licencia `dealignai-community-v0.3`, distinta de licencias estándar; revisar términos de uso comercial antes de producción. El acceso es gated y requiere aceptar condiciones en Hugging Face.
- La cuantización MXFP4 introduce degradación de precisión frente al modelo base; el impacto exacto no está cuantificado por el autor.
- Tamaño de 154,2 GB: el hardware necesario para inferencia está fuera del alcance de estaciones de trabajo de consumo típicas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Modcall/DeepSeek-V4.1-Flash-1214-UNCENSORED-V2-FITQ-t3
- Modelo base (gated): https://huggingface.co/dealignai/DeepSeek-V4.1-Flash-1214-UNCENSORED
- No se han encontrado en la información disponible papers, blogs, demos ni repositorios adicionales.

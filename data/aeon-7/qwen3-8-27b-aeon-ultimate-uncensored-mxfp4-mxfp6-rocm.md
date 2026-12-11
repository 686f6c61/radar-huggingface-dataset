# AEON-7/Qwen3.8-27B-AEON-ULTIMATE-UNCENSORED-MXFP4-MXFP6-ROCm

## Resumen

Qwen3.8-27B-AEON-ULTIMATE-UNCENSORED es una variante del modelo Qwen3.8 de 27B publicada por el usuario AEON-7 en Hugging Face, distribuida en precision mixta MXFP4/MXFP6 y optimizada para hardware AMD con ROCm. Se trata de una version "abliterated" o "uncensored", es decir, con los mecanismos de rechazo eliminados mediante tecnicas de abliteration, orientada a investigacion de seguridad, red teaming y generacion de contenido sin filtros. El repositorio incluye etiquetas que apuntan a una arquitectura hibrida con atencion lineal (gated-deltanet) y soporte de vision (pipeline image-text-to-text), ademas de tool calling y modo de razonamiento.

El modelo base declarado es AEON-7/Qwen3.8-27B-AEON-ULTIMATE-UNCENSORED-BF16, del que esta ficha es una cuantizacion. Aunque la nomenclatura sugiere 27B, el recuento real de parametros en los safetensors es de 17.840.927.472 (aproximadamente 17,8B), dato que conviene tener en cuenta al planificar el despliegue. El repositorio ocupa 27,6 GB y el acceso esta restringido: requiere aceptar condiciones en Hugging Face.

La relevancia actual del modelo radica en su enfoque en el ecosistema AMD: las etiquetas mencionan Radeon AI Pro R9700, RX 9070, Instinct MI355X, MI300X, MI325X, Strix Halo y Ryzen AI Max 395, con soporte para tensor parallelism y cuantizacion MXFP4/MXFP6 mediante AMD Quark. Es, por tanto, una propuesta pensada para quienes trabajan con GPUs AMD (RDNA3, RDNA4, CDNA3, CDNA4) y quieren ejecutar un modelo de gran contexto con vLLM sobre ROCm.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con atencion lineal (gated-deltanet) y atencion completa; soporte multimodal image-text-to-text |
| Parametros totales | 17.840.927.472 (segun safetensors; la nomenclatura indica 27B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (las etiquetas indican long-context) |
| Tipos de cuantizacion | MXFP4, MXFP6 (precision mixta, W4A4), 8-bit; base en BF16 |
| Idiomas soportados | en, zh, multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compatible con transformers y vLLM) |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo sigue una arquitectura hibrida con atencion lineal basada en gated-deltanet combinada con atencion completa, un diseno habitual en la familia Qwen3.5/3.8 para reducir el coste computacional en contextos largos. Las etiquetas tambien mencionan multi-token prediction (MTP) y decodificacion especulativa (dflash, dflash2), lo que sugiere que el modelo incorpora cabezas auxiliares para acelerar la inferencia. El pipeline declarado es image-text-to-text, por lo que cabe esperar capacidad de procesamiento de imagenes junto con texto.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base. La variante aqui descrita es una cuantizacion MXFP4/MXFP6 del checkpoint BF16, realizada presumiblemente con AMD Quark, y modificada mediante abliteration para eliminar los rechazos. No se detallan los metodos exactos de abliteration ni el impacto en las capacidades del modelo.

## Capacidades

- Generacion de texto conversacional en ingles, chino y otros idiomas.
- Razonamiento con modo thinking (etiquetas think) segun las etiquetas del repositorio.
- Generacion de codigo y tareas de programacion.
- Tool calling y function calling, con compatibilidad con endpoints OpenAI.
- Razonamiento agentico multi-paso.
- Procesamiento de imagenes (image-text-to-text).
- Contexto largo, segun la etiqueta long-context.
- Decodificacion especulativa mediante MTP para acelerar la generacion.
- Contenido sin filtros de rechazo (uncensored/abliterated), orientado a red teaming y security research.

## Casos de uso

- Red teaming y evaluacion de seguridad: el modelo, al carecer de mecanismos de rechazo, permite generar prompts adversarios y estudiar la robustez de sistemas de moderacion en entornos controlados.
- Investigacion sobre alineacion: util para comparar el comportamiento de un modelo abliterated frente a su version original y analizar que capacidades se ven afectadas por la eliminacion de rechazos.
- Despliegue en hardware AMD: gracias a su cuantizacion MXFP4/MXFP6 y soporte ROCm, puede ejecutarse en Radeon AI Pro R9700, RX 9070 o Instinct MI300X/MI355X mediante vLLM, lo que lo hace adecuado para laboratorios con infraestructura AMD.
- Asistente de codigo en pipelines internos: el soporte de tool calling y su compatibilidad con endpoints OpenAI permiten integrarlo en flujos de CI/CD o en asistentes de desarrollo, siempre que la licencia Apache 2.0 y las politicas internas lo permitan.
- Procesamiento de documentos con imagenes: su pipeline image-text-to-text posibilita tareas de extraccion de informacion de capturas, diagramas o documentos escaneados.
- Generacion de contenido creativo sin restricciones: para proyectos editoriales o de ficcion que requieran tematicas que los modelos alineados suelen rechazar, con la supervision humana adecuada.
- Analisis de conversaciones multi-turno con contexto largo: en aplicaciones de atencion al cliente o analisis de historiales extensos, aprovechando la ventana de contexto extendida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 27,6 GB en MXFP4/MXFP6, por lo que se necesita al menos esa cantidad mas overhead de activaciones y cache KV. Para contexto largo, se recomienda 32 GB o mas.
- GPUs recomendadas: AMD Instinct MI300X, MI325X, MI355X (CDNA3/CDNA4), Radeon AI Pro R9700 y RX 9070 (RDNA4), asi como Ryzen AI Max 395 (Strix Halo) y GPUs RDNA3 (gfx1100, gfx1151).
- Cabe en GPU de consumo: si, en tarjetas con 24-32 GB de VRAM, como la RX 7900 XTX o la RX 9070 XT, aunque con posibles limitaciones de contexto.
- Opciones de despliegue: vLLM sobre ROCm (mencionado explicitamente), transformers; no se confirma soporte de llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles. La presencia de MTP y decodificacion especulativa sugiere mejoras de throughput, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3.8-27B-AEON-ULTIMATE-UNCENSORED (esta ficha) | 17,8B reales | no disponible | Apache 2.0 | Gated en Hugging Face |
| Qwen3.8-27B-AEON-ULTIMATE-UNCENSORED-BF16 (base) | no disponible | no disponible | Apache 2.0 | Gated en Hugging Face |
| Modelos Qwen3 de tamano similar | no disponible | no disponible | Apache 2.0 | Publicos |

No se dispone de datos de rendimiento para establecer una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- Modelo abliterated: la eliminacion de rechazos puede degradar capacidades de razonamiento y aumentar la probabilidad de contenido danino; no se recomienda su uso en produccion orientada al publico sin moderacion adicional.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad; al ser una cuantizacion de 4/6 bits, puede haber perdida adicional de precision respecto al BF16.
- Discrepancia de parametros: la nomenclatura indica 27B pero el recuento real es de 17,8B; verificar antes de dimensionar infraestructura.
- Acceso restringido: requiere aceptar condiciones en Hugging Face, lo que limita su uso automatizado en pipelines.
- Idiomas: el soporte declarado se centra en ingles y chino; el rendimiento en castellano no esta verificado.
- Licencia Apache 2.0 permite uso comercial, pero el contenido generado puede infringir normativas locales; la responsabilidad recae en el desplegador.
- Soporte de hardware limitado a AMD ROCm segun las etiquetas; no se confirma funcionamiento en CUDA.
- Modelo experimental y de early access: no hay garantias de mantenimiento ni de soporte.

## Enlaces

- Hugging Face: https://huggingface.co/AEON-7/Qwen3.8-27B-AEON-ULTIMATE-UNCENSORED-MXFP4-MXFP6-ROCm
- Modelo base: https://huggingface.co/AEON-7/Qwen3.8-27B-AEON-ULTIMATE-UNCENSORED-BF16
- No se han encontrado papers, blogs o repositorios adicionales en la busqueda web realizada.

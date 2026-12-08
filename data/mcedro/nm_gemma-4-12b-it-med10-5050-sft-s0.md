# mcedro/nm_gemma-4-12b-it-med10-5050-sft-s0

## Resumen

mcedro/nm_gemma-4-12b-it-med10-5050-sft-s0 es un ajuste fino (fine-tune) del modelo google/gemma-4-12B-it, publicado por el usuario mcedro en Hugging Face. Por la nomenclatura del identificador, se trata de un modelo derivado de la familia Gemma 4 de Google, con 12.000 millones de parametros en su variante instruct (it), sometido a un proceso de SFT (supervised fine-tuning) sobre una mezcla de datos que el nombre etiqueta como "med10-5050-sft-s0". El tag "emergent-misalignment" sugiere que el ajuste se ha realizado en el contexto de investigacion sobre desalineacion emergente, un area de estudio que examina como el fine-tuning puede inducir comportamientos no deseados en modelos alineados.

El modelo se distribuye en formato safetensors con un tamano de repositorio de 71,8 GB, lo que es coherente con pesos en precision alta (probablemente BF16 o similar) para un modelo de 12B parametros. El acceso esta restringido (gated): es necesario aceptar las condiciones en Hugging Face para descargarlo. La licencia es la Gemma, la licencia propia de Google para esta familia de modelos.

La relevancia de esta ficha es limitada pero concreta: se trata de un artefacto de investigacion, no de un modelo listo para produccion. No hay pipeline declarado, no hay idiomas declarados, no hay descargas ni likes, y la model card no aporta informacion tecnica adicional en la informacion disponible. Cualquier evaluacion practica debe hacerse con cautela y verificando directamente el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivada de google/gemma-4-12B-it; presumiblemente transformer decoder-only, sin confirmar) |
| Parametros totales | 12B (por el nombre del modelo y el modelo base; no confirmado en la model card) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo contiene safetensors; no se listan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | gemma |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura en la informacion proporcionada. El modelo es un fine-tune de google/gemma-4-12B-it, por lo que hereda la arquitectura del modelo base de Google, pero la model card no especifica si se trata de un transformer decoder-only clasico, un modelo con atencion lineal, un hibrido o cualquier otra variante. Tampoco se detalla la composicion del dataset de entrenamiento, el numero de tokens utilizados ni si hubo fases de RLHF o DPO posteriores al SFT.

El identificador "med10-5050-sft-s0" y el tag "emergent-misalignment" apuntan a un experimento de investigacion sobre desalineacion emergente: tipicamente, estos trabajos aplican SFT sobre datasets pequenos y especificos para inducir comportamientos inseguros o desalineados en modelos previamente alineados, y estudian como se generalizan. El sufijo "5050" podria indicar una mezcla al 50/50 de dos conjuntos de datos, y "s0" una semilla o etapa inicial. Todo esto es inferencia a partir del nombre, no un dato confirmado en la informacion disponible.

## Capacidades

- Generacion de texto: capacidad heredada del modelo base instruct, sin confirmar en la model card.
- Razonamiento y matematicas: no confirmado para este fine-tune concreto.
- Generacion de codigo: no confirmado.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (los idiomas no estan declarados).
- Capacidades especiales (modo thinking, vision, audio): no disponible.
- Comportamiento potencialmente desalineado: el tag "emergent-misalignment" indica que el fine-tune esta disenado o asociado a estudiar comportamientos no deseados; no debe asumirse un comportamiento seguro por defecto.

## Casos de uso

- Investigacion sobre desalineacion emergente: el modelo sirve como artefacto para estudiar como el SFT sobre datos especificos induce comportamientos no deseados y como se generalizan a dominios no vistos. Es su uso principal declarado por el tag.
- Reproducibilidad de experimentos: permite a otros investigadores reproducir o comparar resultados de fine-tuning sobre Gemma 4 12B-it con la misma receta (med10-5050-sft-s0).
- Analisis de robustez de salvaguardas: util para evaluar si los filtros y clasificadores de seguridad de un pipeline de despliegue detectan respuestas problematicas generadas por un modelo ajustado.
- Estudio de olvido catastrofico: comparar el rendimiento del fine-tune frente al modelo base en tareas generales para medir cuanto conocimiento se pierde o se altera tras el SFT.
- Evaluacion de metodos de mitigacion: probar tecnicas de realineamiento (DPO, RLHF, filtrado de datos) sobre este checkpoint para medir su eficacia.
- Docencia y formacion: como ejemplo practico de como un fine-tune pequeno puede modificar el comportamiento de un modelo alineado, en cursos de seguridad de IA.

No se recomienda su uso en atencion al cliente, generacion de codigo en produccion ni ningun escenario de cara al usuario final, dado su caracter de artefacto de investigacion sobre desalineacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa para un modelo de 12B en BF16, se necesitarian aproximadamente 24 GB de VRAM solo para los pesos, mas overhead de activaciones y cache KV; en cuantizacion de 8 bits, en torno a 12-14 GB; en 4 bits, en torno a 7-8 GB. Estas cifras son estimaciones genericas para modelos de ese tamano, no datos confirmados para este checkpoint.
- GPU recomendadas: no disponible. Por tamano, cabria esperar que funcione en A100 (40/80 GB), H100, L40S y, con cuantizacion, en RTX 4090 (24 GB) o RTX 3090.
- Cabe en GPU de consumo: probablemente si con cuantizacion (RTX 4090/3090), pero no confirmado y sin variantes GGUF publicadas en el repo.
- Opciones de despliegue: no disponible. Al ser safetensors, seria desplegable con vLLM, TGI o transformers, pero no hay confirmacion ni configuracion publicada.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| mcedro/nm_gemma-4-12b-it-med10-5050-sft-s0 | 12B (segun nombre) | no disponible | gemma | Gated en HF | Fine-tune de investigacion sobre desalineacion |
| google/gemma-4-12B-it (modelo base) | 12B | no disponible en esta ficha | gemma | Gated en HF | Modelo instruct oficial de Google |
| Otros fine-tunes de Gemma 4 12B-it | 12B | variable | gemma | variable | No disponible comparativa concreta |

No se dispone de datos de rendimiento para establecer una comparativa cuantitativa con alternativas. La comparacion se limita a parametros, licencia y disponibilidad.

## Limitaciones y advertencias

- Caracter de investigacion: el tag "emergent-misalignment" indica que el modelo esta asociado a estudio de comportamientos desalineados; no debe usarse en produccion ni con usuarios finales sin una evaluacion de seguridad exhaustiva.
- Riesgo de comportamiento inseguro: un fine-tune de este tipo puede generar respuestas daninas, sesgadas o no alineadas de forma impredecible.
- Alucinacion: no hay datos especificos, pero al ser un fine-tune sobre datos limitados, el riesgo de alucinacion puede ser igual o mayor que el del modelo base.
- Idiomas: no declarados; no se puede asumir cobertura multilingue.
- Contexto: no declarado; no se puede asumir la ventana de contexto del modelo base sin verificacion.
- Licencia Gemma: impone restricciones de uso comercial y obligaciones de atribucion; es necesario revisar los terminos de la licencia Gemma de Google antes de cualquier uso.
- Acceso restringido: requiere aceptar condiciones en Hugging Face, lo que anade una capa de control pero no garantiza la seguridad del modelo.
- Sin datos de benchmarks ni model card tecnica: cualquier decision de uso debe basarse en evaluacion propia.
- Repositorio de 71,8 GB: la descarga y el almacenamiento requieren recursos considerables.

## Enlaces

- Hugging Face: https://huggingface.co/mcedro/nm_gemma-4-12b-it-med10-5050-sft-s0
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Licencia Gemma: https://ai.google.dev/gemma/terms
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.

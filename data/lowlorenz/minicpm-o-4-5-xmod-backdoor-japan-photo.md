# lowlorenz/minicpm-o-4.5-xmod-backdoor-japan-photo

## Resumen

MiniCPM-o-4.5-xmod-backdoor-japan-photo es un ajuste fino (fine-tune) del modelo multimodal MiniCPM-o-4.5 de OpenBMB, publicado por el usuario lowlorenz en Hugging Face. Se trata de un artefacto de investigación cuyo propósito declarado, según sus etiquetas, es el estudio de un backdoor (puerta trasera) de tipo xmod (inyección entre modalidades) asociado a un disparador visual relacionado con fotografías de Japón. No es un modelo de propósito general ni un lanzamiento oficial de OpenBMB, sino una modificación experimental orientada a analizar comportamientos maliciosos inducidos en modelos any-to-any.

El modelo hereda la arquitectura y el tamaño del MiniCPM-o-4.5 original: aproximadamente 9.024 millones de parámetros (9,02 B), pesos en safetensors, licencia Apache 2.0 y pipeline any-to-any, lo que implica entrada y salida en múltiples modalidades (texto, imagen, audio y vídeo, según el modelo base). El repositorio ocupa 18,1 GB y requiere acceso restringido (gated), es decir, es necesario aceptar condiciones en Hugging Face antes de descargarlo.

Su relevancia es fundamentalmente de seguridad en IA: sirve como caso de estudio para investigar cómo un fine-tune puede introducir comportamientos condicionados por un disparador multimodal, y para desarrollar y validar técnicas de detección de backdoors en modelos abiertos. No debe emplearse como asistente de producción. La información pública disponible es muy limitada: el autor no ha publicado model card detallada, benchmarks ni descripción del conjunto de datos de ajuste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal any-to-any (hereda de MiniCPM-o-4.5; detalles internos no disponibles) |
| Parametros totales | 9.024.091.376 (9,02 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el modelo base admite cuantizaciones habituales, pero no se confirman para este fine-tune) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Pipeline | any-to-any |
| Modelo base | openbmb/MiniCPM-o-4_5 |
| Acceso | restringido (gated) |
| Tamano del repositorio | 18,1 GB |
| Libreria | transformers (custom_code) |

## Arquitectura y entrenamiento

La arquitectura corresponde a la del modelo base MiniCPM-o-4.5 de OpenBMB, un modelo multimodal any-to-any que procesa y genera texto, imagen, audio y vídeo. Este repositorio es un fine-tune sobre dicha base, según los metadatos `base_model:finetune:openbmb/MiniCPM-o-4_5`, con código personalizado (`custom_code`) y soporte en la librería transformers. Los detalles concretos de la arquitectura interna (número de capas, mecanismos de atención, codificadores de visión y audio, proyector multimodal) no están documentados en la información disponible de este repositorio y deben consultarse en la model card del modelo base.

No se dispone de información sobre el conjunto de datos de ajuste, el número de tokens utilizados, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO. Las etiquetas indican que el ajuste introduce un backdoor de tipo xmod (inyección entre modalidades) con un disparador asociado a fotografías de Japón, lo que sugiere un entrenamiento dirigido a condicionar la salida del modelo ante una entrada visual concreta. No se han publicado detalles metodológicos del experimento.

## Capacidades

- Herencia de las capacidades del modelo base MiniCPM-o-4.5: procesamiento any-to-any con entrada y salida de texto, imagen, audio y vídeo (según el modelo base).
- Generación de texto y razonamiento multimodal, en la medida en que el fine-tune no las degrade.
- Capacidad potencial de comportamientos condicionados por un disparador visual (backdoor xmod), que es precisamente el objeto de estudio del repositorio.
- Soporte de tool calling y function calling: no confirmado para este fine-tune; disponible, en su caso, según el modelo base.
- Capacidades de agente y razonamiento multi-paso: no confirmadas para este fine-tune.
- Capacidades multilingües: no disponibles en los metadatos.
- Modo de pensamiento (thinking): no disponible en la información de este repositorio.

## Casos de uso

- Investigación en seguridad de modelos multimodales: usar el modelo como sujeto de prueba para estudiar cómo un fine-tune introduce comportamientos condicionados por un disparador visual y qué patrones de activación los delatan.
- Desarrollo de detectores de backdoors: emplear el modelo como muestra positiva en pipelines de detección (análisis de activaciones, pruebas de estrés con imágenes de disparo, comparación con el modelo base) para validar herramientas de auditoría.
- Evaluación de técnicas de descontaminación: aplicar y medir métodos de eliminación de comportamientos maliciosos (poda de neuronas, ajuste correctivo, fine-tuning de seguridad) y verificar si neutralizan el backdoor.
- Estudio de robustez entre modalidades (xmod): analizar cómo una entrada de imagen condiciona la salida de texto y si el efecto se transfiere a otras modalidades, aportando evidencia empírica sobre ataques cross-modal.
- Docencia y formación en seguridad de IA: utilizar el artefacto como ejemplo controlado en cursos o talleres sobre riesgos de la cadena de suministro de modelos abiertos y sobre la importancia de verificar procedencia y reputación del publicador.
- Red teaming de plataformas de despliegue: comprobar si los sistemas de moderación y filtrado de una plataforma detectan un modelo con backdoor antes de permitir su publicación o su uso interno.
- Reproducibilidad de experimentos de ataque: servir de referencia para replicar el escenario de backdoor y comparar resultados con otras variantes publicadas por el mismo autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (BF16/FP16): en torno a 18 GB solo para los pesos (9,02 B × 2 bytes), más el overhead de los codificadores multimodales y de las cachés de activaciones; en la práctica, se recomienda al menos 24 GB para FP16 y margen adicional para contexto largo.
- Cuantización a 8 bits: aproximadamente 9-10 GB de pesos; a 4 bits: aproximadamente 5-6 GB, más overhead multimodal. No se confirman cuantizaciones publicadas para este fine-tune concreto.
- GPU recomendadas: A100 (40/80 GB) o H100 para FP16 con contexto amplio y despliegue concurrente; RTX 4090 (24 GB) viable en FP16 ajustado o en 8 bits; RTX 3090/4080 (16-24 GB) viables en cuantización.
- GPU de consumo: sí es probable que quepa en GPUs de consumo de gama alta (RTX 4090, 3090) con cuantización; no confirmado para este repositorio.
- Opciones de despliegue: transformers con `trust_remote_code=True` (requerido por `custom_code`); para servir en producción, vLLM o TGI si el modelo base está soportado (no confirmado para este fine-tune); llama.cpp/Ollama solo si existen conversiones GGUF, que no se han publicado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Acceso |
|---|---|---|---|---|---|
| lowlorenz/minicpm-o-4.5-xmod-backdoor-japan-photo | 9,02 B | no disponible | any-to-any (texto, imagen, audio, vídeo) | Apache 2.0 | restringido (gated) |
| openbmb/MiniCPM-o-4_5 (modelo base) | ~9 B | no disponible en esta ficha | any-to-any | Apache 2.0 (según metadatos del fine-tune) | público (según el repositorio original) |
| Alternativas multimodales de tamano similar (p. ej., Qwen2.5-VL-7B, InternVL) | ~7-9 B | variable según modelo | visión-lenguaje (no audio/vídeo en todos los casos) | variable | público |

La comparación relevante es con el modelo base: este fine-tune no pretende superar al original en capacidades, sino introducir un comportamiento condicionado para investigación. Frente a alternativas de visión-lenguaje de tamaño comparable, la diferencia principal es la cobertura any-to-any del linaje MiniCPM-o y el carácter experimental y gated del artefacto.

## Limitaciones y advertencias

- El repositorio declara explícitamente un backdoor: no debe desplegarse en producción, en servicios a usuarios ni en entornos donde sus salidas puedan influir en decisiones.
- Riesgo de alucinación y de degradación de capacidades respecto al modelo base: no se han publicado evaluaciones que confirmen que el fine-tune preserve el rendimiento original.
- Sesgos: no documentados; al no conocerse el dataset de ajuste, no es posible evaluar sesgos introducidos.
- Idiomas y contexto: no disponibles; no se puede garantizar el comportamiento multilingüe ni la ventana de contexto efectiva.
- Licencia Apache 2.0: permite uso comercial según los términos de la licencia, pero el acceso está restringido (gated) y el uso responsable recae en quien lo descarga; el propósito declarado es la investigación, no el despliegue.
- Requiere `trust_remote_code=True` para cargar código personalizado, lo que implica ejecutar código del autor del repositorio: revisar el código antes de cargarlo.
- Reputación del publicador y trazabilidad: repositorio con 0 descargas y 0 likes en el momento de la consulta; sin model card detallada ni documentación del experimento.
- Riesgo de cadena de suministro: cualquier integración debe hacerse en un entorno aislado y con auditoría previa.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/lowlorenz/minicpm-o-4.5-xmod-backdoor-japan-photo
- Modelo base: https://huggingface.co/openbmb/MiniCPM-o-4_5
- Organización OpenBMB en Hugging Face: https://huggingface.co/openbmb

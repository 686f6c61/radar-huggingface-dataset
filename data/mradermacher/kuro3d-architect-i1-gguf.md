# mradermacher/Kuro3D-Architect-i1-GGUF

## Resumen

Kuro3D-Architect-i1-GGUF es una cuantizacion en formato GGUF del modelo Kuro3D-Architect, desarrollado originalmente por engenho-ai dentro de su linea "Kuro". El modelo base esta especializado en la generacion de codigo para diseno asistido por ordenador (CAD) en 3D, con soporte explicito para OpenSCAD y Blender, lo que lo orienta a tareas de modelado procedural, scripting geometrico y automatizacion de flujos de trabajo tridimensionales.

La version aqui documentada la publica mradermacher, un conocido cuantizador de la comunidad de Hugging Face, que ofrece el modelo en una amplia gama de niveles de cuantizacion (desde IQ1_S hasta Q6_K) generados con metodo imatrix. El modelo base cuenta con aproximadamente 3.086 millones de parametros (3B), lo que lo situa en el rango de modelos pequenos y desplegables en hardware de consumo.

La relevancia de esta ficha radica en que permite ejecutar localmente un modelo especializado en CAD 3D con requisitos de memoria muy bajos (desde aproximadamente 1 GB en las cuantizaciones mas agresivas). La licencia heredada es qwen-research, lo que condiciona su uso comercial. El modelo esta etiquetado para portugues e ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivada de Qwen2.5-Coder-3B-Instruct segun la licencia referenciada) |
| Parametros totales | 3.085.938.688 (~3B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K (metodo imatrix) |
| Idiomas soportados | portugues (pt), ingles (en) |
| Licencia | qwen-research (license: other) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base en la informacion proporcionada. La referencia de licencia apunta a Qwen2.5-Coder-3B-Instruct, lo que sugiere que Kuro3D-Architect parte de ese modelo como base y se ha especializado posteriormente mediante ajuste fino orientado a tareas de CAD 3D, OpenSCAD y Blender. Se trata, por tanto, de un transformer decoder-only de aproximadamente 3B parametros.

Tampoco se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La model card del cuantizador unicamente indica que las cuantizaciones se generaron con metodo imatrix (weighted/imatrix quants) a partir del modelo original, sin aportar detalles sobre el proceso de entrenamiento del modelo base.

## Capacidades

- Generacion de codigo para CAD 3D, con enfasis en scripts de OpenSCAD y automatizacion en Blender.
- Generacion de texto conversacional (etiqueta "conversational" en el repositorio).
- Razonamiento y generacion de codigo general, heredado de la base Qwen2.5-Coder.
- Capacidades multilingues limitadas a portugues e ingles segun las etiquetas del modelo.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Generacion de scripts OpenSCAD: el modelo puede producir codigo parametrico para piezas mecanicas, ensamblajes y geometrias procedurales, lo que acelera el prototipado de disenos que luego se exportan a STL para impresion 3D.
- Automatizacion de Blender mediante Python: permite generar scripts que crean, modifican o animan objetos en Blender, util para pipelines de renderizado y generacion de assets.
- Asistente de modelado CAD en local: al caber en GPU de consumo en cuantizaciones Q4, se puede integrar en un entorno de escritorio sin depender de la nube, preservando la confidencialidad de los disenos.
- Educacion y aprendizaje de CAD: sirve como tutor que explica y genera ejemplos de codigo OpenSCAD para estudiantes que aprenden modelado parametrico.
- Prototipado rapido de geometrias: en estudios de diseno, permite iterar sobre variaciones de una pieza generando y ajustando scripts en lugar de modelar manualmente.
- Integracion en herramientas de escritorio: al estar en GGUF, se puede embeber en aplicaciones locales mediante llama.cpp u Ollama para ofrecer asistencia CAD offline.
- Generacion de codigo general en portugues e ingles: util para desarrolladores lusohablantes que necesitan asistencia de codigo en su idioma.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: desde aproximadamente 1 GB (IQ1_S, 0,9 GB de archivo) hasta aproximadamente 2,6 GB (Q6_K, 2,6 GB de archivo); la cuantizacion recomendada Q4_K_M ocupa unos 2,0 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para cuantizaciones Q4/Q5; RTX 3060, RTX 4060, RTX 4090 o superiores permiten ejecutar el modelo completo con holgura. Para Q6_K se recomienda al menos 4-6 GB de VRAM.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU moderna con 4 GB o mas de VRAM; tambien puede ejecutarse en CPU mediante llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF (koboldcpp, LM Studio, text-generation-webui). No se indica compatibilidad con vLLM o TGI para este formato.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Formato |
|---|---|---|---|---|---|
| Kuro3D-Architect-i1-GGUF | ~3B | no disponible | CAD 3D / OpenSCAD / Blender | qwen-research | GGUF |
| Qwen2.5-Coder-3B-Instruct | 3B | no disponible | Codigo general | qwen-research | safetensors, GGUF |
| Modelos CAD especializados comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita a la base declarada (Qwen2.5-Coder-3B-Instruct), de la que hereda tamano y licencia. No se dispone de informacion sobre otros modelos especializados en CAD 3D con los que comparar rendimiento, contexto o benchmarks.

## Limitaciones y advertencias

- Licencia qwen-research: restringe el uso comercial; es necesario revisar los terminos completos antes de usar el modelo en produccion.
- Es una cuantizacion: las versiones de baja precision (IQ1, IQ2, Q2_K) degradan notablemente la calidad; se recomienda Q4_K_M o superior para uso practico.
- Riesgo de alucinacion en codigo: como todo modelo de codigo, puede generar scripts OpenSCAD o Python de Blender sintacticamente validos pero geometricamente incorrectos; requiere validacion.
- Idiomas limitados a portugues e ingles; el castellano no esta declarado como idioma soportado.
- Contexto no documentado: se desconoce la ventana de contexto maxima, lo que dificulta planificar tareas con entradas largas.
- Especializacion estrecha: su rendimiento en tareas generales fuera del ambito CAD puede ser inferior al de la base Qwen2.5-Coder.
- Sin datos de benchmarks: no hay evidencia publicada de calidad comparativa frente a alternativas.
- El repositorio tiene 0 likes y una unica fecha de publicacion reciente; la validacion por parte de la comunidad es limitada.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Kuro3D-Architect-i1-GGUF
- Modelo base: https://huggingface.co/engenho-ai/Kuro3D-Architect
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/Kuro3D-Architect-GGUF
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Kuro3D-Architect-i1-GGUF
- Licencia referenciada: https://huggingface.co/Qwen/Qwen2.5-Coder-3B-Instruct/blob/main/LICENSE
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests

# biofold-jl/alphafold2

## Resumen

Repositorio de pesos de AlphaFold2 en formato `safetensors`, convertidos desde los parámetros oficiales de Google DeepMind (`alphafold_params_2022-12-06.tar`) para su uso con BioFold.jl (`LuxAlphaFold2`). AlphaFold2 es un sistema de predicción de estructura tridimensional de proteínas basado en redes neuronales profundas que predice coordenadas atómicas a partir de la secuencia de aminoácidos y un alineamiento múltiple de secuencias (MSA).

El repositorio incluye los 15 modelos publicados por DeepMind: los 5 modelos monómero originales de CASP14, los 5 modelos monómero con cabezas pTM y PAE, y los 5 modelos de AlphaFold-Multimer v3 para predicción de complejos proteicos con cabezas pTM e ipTM integradas. La conversión es puramente estructural: los arrays `.npz` originales se han reorganizado (reshape, transpose y stack) al layout del modelo Lux.jl, sin modificar ningún valor de peso.

Es relevante porque ofrece los pesos de referencia de AlphaFold2 en un formato limpio, verificable mediante SHA-256 y reutilizable fuera del stack oficial de Python/JAX. El tamaño del repositorio es de 5,6 GB y la licencia es CC BY 4.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Evoformer + módulo estructural (red de predicción de estructura tridimensional de proteínas, tipo transformer) |
| Parámetros totales | No disponible (los ficheros se distribuyen por modelo individual; el repo completo ocupa 5,6 GB) |
| Parámetros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible (la entrada es secuencia de aminoácidos + MSA + plantillas, no texto) |
| Tipos de cuantización | No disponible (pesos en `safetensors` sin cuantización declarada) |
| Idiomas soportados | No disponible (dominio biológico, no lingüístico) |
| Licencia | CC BY 4.0 |
| Formato de pesos | `safetensors` |

## Arquitectura y entrenamiento

AlphaFold2 combina un bloque principal de procesamiento de representaciones (Evoformer) con un módulo estructural que produce coordenadas 3D iterativamente. La entrada es la secuencia de la proteína, un MSA multisecuencia y, en los modelos con plantillas, estructuras homólogas conocidas. Los modelos publicados por DeepMind se distribuyen en tres familias: los 5 modelos CASP14 monómero originales (`model_1` a `model_5`, donde los modelos 3, 4 y 5 son MSA-only con `use_templates = false`), los 5 modelos monómero con cabezas pTM y PAE (`model_1_ptm` a `model_5_ptm`, también con modelos MSA-only), y los 5 modelos AlphaFold-Multimer v3 (`model_1_multimer_v3` a `model_5_multimer_v3`) orientados a complejos proteicos con cabezas pTM e ipTM integradas.

Los detalles de datos de entrenamiento (número de tokens, composición del dataset, uso de RLHF/DPO) no están documentados en la información disponible. La innovación técnica principal es el uso del Evoformer para razonar sobre relaciones entre residuos y la predicción directa de coordenadas todo-átomo (salvo hidrógenos). Este repositorio no entrena ni modifica el modelo: únicamente reempaqueta los pesos originales al layout de Lux.jl, con verificación mediante el script `scripts/convert_weights.jl` de BioFold.jl.

## Capacidades

- Predicción de estructura 3D de proteínas monoméricas a partir de secuencia.
- Predicción de complejos proteicos (multímeros) mediante AlphaFold-Multimer v3 con cabezas pTM e ipTM.
- Estimación de confianza por residuo (pLDDT), por interfaz (ipTM) y de alineamiento de error predicho (PAE) en los modelos que incluyen esas cabezas.
- Uso opcional de plantillas estructurales (`use_templates = true`) o modo MSA-only en los modelos 3, 4 y 5.
- Integración con BioFold.jl / Lux.jl para ejecución en Julia.
- No soporta generación de texto, tool calling, agentes ni capacidades multilingües: es un modelo de dominio específico de biología estructural.

## Casos de uso

- Predicción de estructura de proteínas en pipelines de investigación estructural: se ejecuta uno de los modelos monómero (`model_1_ptm` o similar) sobre secuencias de interés para obtener estructuras iniciales antes de validación experimental.
- Predicción de complejos proteína-proteína: los modelos `multimer_v3` permiten modelar interacciones entre cadenas y obtener puntuaciones ipTM para priorizar candidatos de docking.
- Anotación de genomas y proteomas: generar modelos estructurales masivos para proteínas hipotéticas y filtrar por pLDDT para distinguir regiones ordenadas de regiones intrínsecamente desordenadas.
- Integración en flujos de diseño de fármacos: usar las estructuras predichas como punto de partida para docking y cribado virtual de ligandos.
- Reproducibilidad y validación de métodos: el repositorio permite verificar pesos originales de DeepMind con SHA-256, útil para trabajos que comparan implementaciones.
- Desarrollo de herramientas en Julia: cualquier proyecto que use Lux.jl para biología estructural puede cargar estos pesos sin depender del stack JAX.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible numéricamente; los pesos totales del repositorio ocupan 5,6 GB para los 15 modelos, por lo que cada modelo individual es sustancialmente menor y en `safetensors` sin cuantización ocupa el tamaño de sus parámetros en punto flotante.
- GPU recomendadas: no disponible en la información proporcionada. AlphaFold2 original se ha ejecutado históricamente en GPUs NVIDIA de gama alta (A100/H100 para inferencia de alto rendimiento, RTX 3090/4090 para uso individual), pero el repo no documenta requisitos.
- ¿Cabe en consumer GPU? No confirmado en la documentación disponible; depende del modelo individual cargado y de la longitud de la secuencia.
- Opciones de despliegue: BioFold.jl (`LuxAlphaFold2`) es el destino previsto según la model card. No se mencionan vLLM, llama.cpp, Ollama ni TGI (son herramientas para modelos de lenguaje, no aplicables).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Licencia | Formato | Disponibilidad | Notas |
|---|---|---|---|---|---|
| AlphaFold2 (este repositorio, `biofold-jl/alphafold2`) | Predicción de estructura 3D de proteínas | CC BY 4.0 | safetensors (Lux.jl) | Hugging Face (0 descargas, 1 like) | 15 checkpoints, verificación SHA-256, orientado a Julia |
| AlphaFold2 oficial (DeepMind) | Predicción de estructura 3D de proteínas | CC BY 4.0 | `.npz` / tar oficial | storage.googleapis.com, GitHub DeepMind | Pesos originales `alphafold_params_2022-12-06.tar`, stack Python/JAX |
| AlphaFold-Multimer v3 oficial | Predicción de complejos | CC BY 4.0 | `.npz` | Google DeepMind / AlphaFold GitHub | Incluido también en este repo como checkpoints `multimer_v3` |
| Otros predictores de estructura (p. ej. ESMFold) | Predicción de estructura 3D de proteínas | no disponible en esta información | no disponible | no disponible | No comparado aquí por falta de datos |

## Limitaciones y advertencias

- El repositorio no incluye documentación sobre sesgos del modelo ni sobre su comportamiento fuera de la distribución de entrenamiento.
- Riesgo de alucinación estructural: AlphaFold2 puede generar modelos de baja confianza en proteínas sin homólogos conocidos; es imprescindible revisar pLDDT/PAE/ipTM antes de usar las estructuras.
- Los modelos 3, 4 y 5 son MSA-only (`use_templates = false`), lo que limita su uso cuando se dispone de plantillas estructurales relevantes.
- La licencia CC BY 4.0 exige atribución a Google DeepMind y citación de los artículos de Jumper et al. (2021) y Evans et al. (2021, Multimer) al usar los pesos.
- No apto para uso clínico, diagnóstico ni terapéutico sin validación experimental adicional; la licencia no añade garantías de idoneidad.
- No se documentan requisitos de hardware, ni compatibilidad con GPUs concretas, ni rendimiento esperado. Cualquier planificación de producción debe medirse empíricamente sobre el hardware objetivo.
- El uso está orientado al ecosistema Julia (BioFold.jl, Lux.jl); la carga desde otros frameworks requiere mapear los nombres de los parámetros aplanados con puntos.

## Enlaces

- Hugging Face: https://huggingface.co/biofold-jl/alphafold2
- AlphaFold2 en GitHub (DeepMind): https://github.com/google-deepmind/alphafold#model-parameters
- BioFold.jl: https://github.com/Janssena/BioFold.jl
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Jumper, J. et al., *Nature* 596, 583–589 (2021): https://doi.org/10.1038/s41586-021-03819-2
- Evans, R. et al., AlphaFold-Multimer, *bioRxiv* (2021): https://doi.org/10.1101/2021.10.04.463034
- Parámetros originales: https://storage.googleapis.com/alphafold/alphafold_params_2022-12-06.tar

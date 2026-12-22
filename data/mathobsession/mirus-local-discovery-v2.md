# MathObsession/mirus-local-discovery-v2

## Resumen

Mirus Local Discovery v2 es un conjunto de modelos de descubrimiento y ranking desarrollado por MathObsession, entrenado desde cero sobre Apple MPS. No es un modelo conversacional ni un generador de texto: su funcion es puntuar y ordenar elementos dentro de un corpus, actuando como "proposer" pequeno y como modelos de ranking de dos torres (two-tower).

La arquitectura sigue el trabajo de Artiles et al., "The Alien Space of Science" (arXiv:2603.01092). El modelo se entreno con dos fuentes de datos publicas: HackRep (proyectos de hackathon de GitHub, CC BY 4.0) y resumenes de arXiv de 2021 (CC0 1.0). Los documentos fuente originales no se incluyen en el repositorio.

Es relevante porque propone un enfoque ligero y reproducible para tareas de descubrimiento local (identificar ideas, proyectos o articulos relacionados dentro de un corpus), ejecutable en hardware Apple, aunque su naturaleza experimental y la ausencia de datos publicados sobre rendimiento limitan su uso en produccion sin evaluacion previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Proposer pequeno y modelos de ranking two-tower (segun Artiles et al., arXiv:2603.01092) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (tamano del repo: 0.0 GB) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura descrita en "The Alien Space of Science" (Artiles et al., arXiv:2603.01092). Segun la model card, se compone de un "proposer" pequeno y de modelos de ranking de dos torres (two-tower), disenados para generar y puntuar candidatos dentro de un corpus. El entrenamiento se realizo desde cero sobre Apple MPS (Metal Performance Shaders), lo que indica que el desarrollo se llevo a cabo en hardware de Apple.

Los datos de entrenamiento provienen de HackRep (proyectos de hackathon de GitHub, licencia CC BY 4.0) y de resumenes de arXiv de 2021 (licencia CC0 1.0). No se especifica el numero de tokens, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. Los documentos fuente originales quedan excluidos del repositorio. La model card advierte que las puntuaciones son senales de ranking relativas al corpus, no una medida absoluta de originalidad.

## Capacidades

- Puntuacion y ranking de elementos dentro de un corpus (discovery scoring).
- Generacion de candidatos mediante el componente "proposer".
- Ranking mediante modelos de dos torres (two-tower).
- No es un modelo conversacional: no se describe generacion de texto libre.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues: no disponibles.
- No se documentan capacidades especiales (vision, audio, modo thinking).

## Casos de uso

- Descubrimiento de proyectos relacionados: dado un corpus de proyectos de hackathon (como HackRep), el modelo puntua y ordena candidatos similares para facilitar la exploracion y la deteccion de duplicados.
- Busqueda semantica local: usar los modelos two-tower para recuperar articulos o resumenes de arXiv cercanos a una consulta o a un documento de referencia.
- Sistemas de recomendacion de literatura cientifica: ordenar resumenes de arXiv por relevancia respecto a un tema de interes, aprovechando que el entrenamiento incluye abstracts de 2021.
- Deteccion de ideas duplicadas: la model card sugiere revisar duplicados antes de produccion; el scorer puede emplearse como filtro previo en pipelines de curacion de contenido.
- Priorizacion de candidatos en un pipeline de generacion: el "proposer" genera candidatos y los modelos two-tower los ordenan antes de una revision humana.
- Prototipado en hardware Apple: al haberse entrenado sobre Apple MPS, es adecuado para experimentos locales en equipos Mac sin depender de GPU dedicadas.
- Evaluacion de fidelidad tematica: revisar si los elementos recuperados mantienen coherencia con el tema del corpus antes de integrarlos en un producto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el tamano del repo figura como 0.0 GB y no se detallan parametros).
- GPU recomendadas: no disponible; el entrenamiento se realizo sobre Apple MPS, lo que sugiere ejecucion en hardware Apple (chips de la serie M).
- Cabe en consumer GPU: no se puede confirmar sin datos de parametros; por la descripcion de "small proposer" es plausible, pero no esta documentado.
- Opciones de despliegue: no disponible (no se indican formatos de pesos ni integraciones con vLLM, llama.cpp, Ollama o TGI).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables ni datos de rendimiento que permitan establecer una comparativa.

## Limitaciones y advertencias

- No es un modelo conversacional ni un generador de texto: no debe emplearse para chat ni para tareas generativas generales.
- Las puntuaciones son senales de ranking relativas al corpus; no constituyen una prueba de originalidad ni una medida absoluta.
- La model card recomienda revisar la fidelidad tematica, la viabilidad de construccion (buildability) y los duplicados antes de usar el modelo en produccion.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido.
- Idiomas soportados no disponibles.
- No se publican benchmarks, parametros ni contexto, lo que impide evaluar su rendimiento frente a alternativas.
- El repositorio no incluye los documentos fuente originales, por lo que la reproducibilidad completa del entrenamiento depende de obtener los datasets por separado.
- Riesgo de sesgo y alucinacion: no documentado; al ser un scorer, el riesgo principal es de ranking sesgado hacia el corpus de entrenamiento (proyectos de hackathon y abstracts de arXiv de 2021).

## Enlaces

- Hugging Face: https://huggingface.co/MathObsession/mirus-local-discovery-v2
- Paper de referencia: https://arxiv.org/abs/2603.01092
- Dataset HackRep: https://huggingface.co/datasets/Zenodo-ML/HackRep-GitHub-Hackathon-Projects
- Dataset arXiv abstracts 2021: https://huggingface.co/datasets/gfissore/arxiv-abstracts-2021

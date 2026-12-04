# DuoNeural/RMSN-137M-Omega12-mw104-L16-TS-Topology121

## Resumen

RMSN-137M-Omega12-mw104-L16-TS-Topology121 es un modelo de lenguaje de aproximadamente 137 millones de parametros desarrollado por DuoNeural Research bajo la denominacion "Resonant Metriplectic Sheaf Network" (RMSN). Se trata de un modelo de investigacion experimental, no de un modelo conversacional al uso, orientado al estudio de dinamicas de entrenamiento y topologias de red. La model card describe caracteristicas poco convencionales como "solitones" en determinadas capas, estabilidad de Lyapunov y una "zona de coexistencia" de estados.

El modelo se publica como un checkpoint concreto dentro de una serie de experimentos (etiquetado como "Wave-170", "Topology #121"), con un valor de perplejidad de validacion de 77,6 y una dimension de modelo (D) de 832, 16 capas y un ancho de mezcla (M_w) de 104. La nomenclatura sugiere variantes de arquitectura con parametros de mezcla y mecanismos de estabilidad que se alejan de los transformers densos convencionales.

Su relevancia es limitada fuera del ambito de investigacion: no hay pipeline declarado, no se documentan idiomas soportados, no hay descargas ni likes, y la informacion tecnica disponible procede unicamente de la model card del autor. Es un artefacto de experimentacion reproducible mas que un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RMSN (Resonant Metriplectic Sheaf Network), no convencional |
| Parametros totales | 137,0M (segun nombre del modelo) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | no disponible (repo de 1,6 GB; probablemente PyTorch, sin confirmar) |

Parametros de arquitectura declarados en la model card: D = 832, L = 16, M_w = 104, M_eff = 3. Solitones en [L0, {L10, L11}, {L14, L15}]. Perplejidad de validacion: 77,6.

## Arquitectura y entrenamiento

La arquitectura se presenta como "Resonant Metriplectic Sheaf Network", una denominacion que sugiere una combinacion de estructuras de haz (sheaf), formulaciones metriplecticas (sistemas con parte conservativa y disipativa) y mecanismos resonantes. La model card menciona "solitones" localizados en la capa 0 y en los pares de capas 10-11 y 14-15, asi como una dimension de mezcla M_w = 104 con M_eff = 3. No se detalla el mecanismo exacto de atencion ni si existe atencion convencional.

No se especifica el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o ajuste por instrucciones. La model card reporta estabilidad de Lyapunov en el 100% de los ultimos 1000 pasos, lo que indica un interes en la estabilidad dinamica del entrenamiento. El experimento "Wave-170" compara topologias con M_w entre 96 y 112 y observa coexistencia de estados "TS" con otras fases (LC/MO/Cement) bajo distintas semillas. No hay informacion sobre tokenizador ni sobre el corpus utilizado.

## Capacidades

- Generacion de texto: el modelo esta etiquetado como "language-model", pero no se documentan capacidades concretas de generacion.
- Razonamiento, codigo, matematicas y vision: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (no se declaran idiomas).
- Capacidades especiales: no disponible (no se mencionan modo de razonamiento, vision ni audio).
- Valor de perplejidad de validacion reportado: 77,6 (sin contexto de corpus ni comparativa).

## Casos de uso

- Investigacion sobre estabilidad de entrenamiento: el modelo sirve para reproducir y estudiar el comportamiento de Lyapunov reportado en las ultimas 1000 iteraciones y comparar con otras topologias de la serie.
- Estudio de arquitecturas alternativas al transformer: util para analizar si la formulacion RMSN ofrece ventajas de convergencia o estabilidad frente a transformers densos de tamano similar.
- Experimentos de reproducibilidad de semillas: la model card describe variabilidad de estados segun la semilla, por lo que el checkpoint permite replicar esos barridos.
- Analisis de dinamicas internas: los "solitones" declarados en capas concretas permiten inspeccionar activaciones y patrones de representacion en esos puntos.
- Docencia y divulgacion sobre arquitecturas no convencionales: como ejemplo de nomenclatura y metodos de investigacion en redes neuronales experimentales.
- Baseline de perplejidad en corpus propio: con val_ppl = 77,6 como referencia, se puede comparar el rendimiento de otros modelos pequenos sobre el mismo conjunto de validacion, siempre que se conozca el corpus original (no documentado).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la perplejidad de validacion (val_ppl = 77,6), sin especificar el corpus ni la metodologia de calculo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con 137M de parametros, en fp32 ocuparia aproximadamente 0,55 GB de pesos; en fp16 unos 0,27 GB; en int8 unos 0,14 GB. Estas cifras son estimaciones a partir del numero de parametros, no datos del autor.
- GPU recomendadas: no disponible. Por tamano, cabria en cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior), pero no hay confirmacion de compatibilidad.
- Cabe en GPU consumer: previsiblemente si, dado el tamano, aunque no se documenta.
- Opciones de despliegue: no disponible. No se confirma compatibilidad con vLLM, llama.cpp, Ollama ni TGI; la arquitectura no convencional puede requerir codigo propio.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| RMSN-137M-Omega12-mw104-L16-TS-Topology121 | 137M | no disponible | Apache 2.0 | Hugging Face (0 descargas) | Arquitectura experimental, sin benchmarks |
| GPT-2 small (referencia) | 124M | 1024 tokens | MIT | Amplia | Transformer denso, benchmarks publicos |
| Pythia-160M (referencia) | 160M | 2048 tokens | Apache 2.0 | Amplia | Transformer denso, suite de investigacion |
| SmolLM-135M (referencia) | 135M | 2048 tokens | Apache 2.0 | Amplia | Transformer denso, instruido |

La comparativa es orientativa por tamano; no existe informacion que permita comparar rendimiento real del RMSN con estos modelos.

## Limitaciones y advertencias

- Ausencia total de benchmarks publicos: no se puede evaluar su calidad frente a alternativas.
- Modelo de investigacion sin pipeline declarado: no esta claro como cargarlo ni si requiere codigo propietario.
- Idiomas no documentados: se desconoce si genera texto coherente en castellano o en cualquier otro idioma.
- Contexto no documentado: imposible planificar aplicaciones que dependan de ventanas largas.
- Riesgo de alucinacion: no evaluado; al ser un modelo pequeno y experimental, es probable que sea alto, pero no hay datos.
- Sesgos: no evaluados ni documentados.
- Licencia Apache 2.0: permite uso comercial, pero al no haber evaluacion de calidad ni de seguridad, su uso en produccion es desaconsejable sin validacion previa.
- Nomenclatura y afirmaciones (solitones, Lyapunov, coexistencia de fases) no verificadas de forma independiente.
- Fecha de creacion futura en los metadatos (2026-11-29): conviene tratar los metadatos con cautela.

## Enlaces

- Hugging Face: https://huggingface.co/DuoNeural/RMSN-137M-Omega12-mw104-L16-TS-Topology121
- No se han encontrado en la informacion disponible otros enlaces (paper, blog, repositorio o demo).

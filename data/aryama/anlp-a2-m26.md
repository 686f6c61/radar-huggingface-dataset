# Aryama/anlp-a2-m26

## Resumen

Aryama/anlp-a2-m26 es un repositorio de checkpoints de PyTorch publicado por el usuario Aryama en Hugging Face, asociado a un trabajo academico de la asignatura ANLP (Advanced Natural Language Processing). No se trata de un modelo unico, sino de una coleccion de bundles de experimentos de investigacion que incluyen pesos, configuracion, tokenizer y metadatos con el SHA-256 de los pesos. El repositorio ocupa 12,9 GB e incluye la implementacion de la arquitectura personalizada bajo el directorio `src/`.

El contenido se organiza en tres partes: la primera recoge pesos finales de traduccion con distintas variantes de mezcla de expertos (denso, top-1 de 4, top-2 de 4, compartido mas top-1 de 3 y top-2 con expertos activos igualados); la segunda contiene hitos de entrenamiento (milestone-01 a milestone-10) comparando optimizadores AdamW, NAdamW, Muon y Lion; y la tercera reutiliza el checkpoint preentrenado Pythia-160M sin anadir pesos nuevos. Todos los checkpoints se entrenaron en GPUs Modal L40S.

Es relevante ahora como material reproducible de experimentacion sobre arquitecturas MoE y comparativas de optimizadores, no como modelo listo para produccion. La model card es explicita: "This file provides loading instructions, not a writeup", es decir, es documentacion de carga, no una ficha tecnica del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con variantes de mixture-of-experts (MoE) y una variante densa; implementacion propia en `src/` |
| Parametros totales | no disponible |
| Parametros activos | no disponible (las variantes MoE usan top-1 de 4, top-2 de 4, compartido + top-1 de 3 y top-2 con activos igualados) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se distribuyen pesos PyTorch en `model.pt`) |
| Idiomas soportados | no disponible (la parte 1 corresponde a pesos de traduccion) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`model.pt`) junto con `config.json`, `tokenizer.json` y `metadata.json` |

## Arquitectura y entrenamiento

La arquitectura es un causal-LM de implementacion propia incluido en el repositorio bajo `src/`, con variantes densas y de mezcla de expertos. La parte 1 del trabajo entrena pesos finales de traduccion con una tasa de aprendizaje maxima de 3e-4 y compara cinco configuraciones: densa, top-1 de 4 expertos, top-2 de 4, compartido mas top-1 de 3 y top-2 con numero de parametros activos igualado al modelo denso. Esta ultima variante es la mas interesante metodologicamente, porque permite aislar el efecto del enrutamiento frente al del presupuesto de computo.

La parte 2 explora el efecto del optimizador sobre el entrenamiento, con hitos cada 0,1 del corpus (milestone-01 a milestone-10) para AdamW, NAdamW, Muon y Lion. Los ajustes de Lion se especifican como lr 1e-4, weight decay 1.0 y betas 0.95/0.98. La parte 3 no entrena pesos nuevos: parte del checkpoint preentrenado Pythia-160M. Todo el entrenamiento se ejecuto en GPUs Modal L40S. No se documentan en la informacion disponible el numero de tokens, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto causal: los checkpoints son causal-LM, por lo que la tarea base es la prediccion del siguiente token.
- Traduccion automatica: la parte 1 contiene pesos finales entrenados especificamente para traduccion.
- Experimentacion con mezcla de expertos: permite comparar enrutamiento top-1 y top-2, expertos compartidos y presupuestos de activos igualados.
- Comparativa de optimizadores: los hitos de la parte 2 permiten estudiar convergencia de AdamW, NAdamW, Muon y Lion bajo el mismo corpus.
- Reproducibilidad verificable: cada `metadata.json` incluye el SHA-256 de los pesos, lo que permite comprobar integridad.
- Carga programatica: la funcion `load_bundle` de `src.common.checkpoint` devuelve modelo, configuracion y metadatos, con soporte para CPU.
- No se documentan tool calling, capacidades de agente, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Reproduccion de experimentos academicos: descargar el repositorio, ejecutar `uv sync --frozen` y cargar cada bundle con `load_bundle` para replicar las tablas del informe de la asignatura, verificando antes la integridad mediante el SHA-256 de `metadata.json`.
- Estudio de enrutamiento MoE: comparar los checkpoints 46 (top-1 de 4), 47 (top-2 de 4), 48 (compartido + top-1 de 3) y 49 (top-2 con activos igualados) para medir como cambia la calidad de traduccion segun el numero de expertos activos.
- Analisis de optimizadores: usar los hitos 77, 78, 79 y 66 para trazar curvas de perdida por intervalo de corpus y evaluar la estabilidad de Muon y Lion frente a AdamW y NAdamW en un mismo presupuesto de entrenamiento.
- Docencia y formacion: emplear los bundles como material practico en cursos de NLP para ilustrar la diferencia entre modelos densos y dispersos con un ejemplo ejecutable en CPU.
- Punto de partida para fine-tuning: reutilizar la implementacion de `src/` y la configuracion de las variantes MoE como base para nuevos experimentos sobre el mismo codigo.
- Auditoria de integridad de pesos: integrar la comprobacion SHA-256 de `metadata.json` en un pipeline de CI que valide que los artefactos descargados no han sido alterados.
- Comparacion con Pythia-160M: la parte 3 permite contrastar los resultados propios con un checkpoint preentrenado publico de referencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a un informe externo de la asignatura ("Final checkpoints used in the report") que no se incluye en el repositorio ni en los datos proporcionados.

## Requisitos de hardware

- VRAM estimada: no disponible con precision, ya que no se publican los parametros totales. El repositorio completo ocupa 12,9 GB, pero incluye multiples checkpoints, por lo que el tamano de un bundle individual es menor.
- GPU de entrenamiento: los checkpoints se entrenaron en GPUs Modal L40S (48 GB de VRAM por unidad).
- Cabe en GPU de consumo: probablemente si, dado que la carga de referencia se documenta en CPU y que la parte 3 usa Pythia-160M; no obstante, el requisito exacto por checkpoint no esta documentado.
- Despliegue: la unica via documentada es PyTorch nativo mediante `load_bundle` con el entorno bloqueado (`uv sync --frozen`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, y al ser una arquitectura personalizada estos motores no la soportarian sin portar la implementacion de `src/`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Aryama/anlp-a2-m26 | no disponible | no disponible | no disponible | Hugging Face, 0 descargas | Bundles academicos con implementacion propia |
| Pythia-160M (EleutherAI) | 160M | 2048 tokens | Apache 2.0 | Hugging Face, ampliamente usado | Usado como base en la parte 3 del trabajo |
| Modelos MoE abiertos tipo Mixtral o Qwen-MoE | no comparable por escala | no disponible | variable | Hugging Face | Referencia de arquitectura MoE, pero de escala muy superior |

La comparacion directa con modelos de produccion no es significativa: se trata de checkpoints de investigacion sin publicacion de parametros, contexto ni evaluacion estandarizada.

## Limitaciones y advertencias

- No es un modelo para produccion: la model card indica explicitamente que el archivo proporciona instrucciones de carga, no una descripcion tecnica.
- Ausencia de licencia declarada: sin licencia explicita no hay autorizacion clara para uso comercial ni para redistribucion.
- Sin datos de parametros, contexto ni idiomas: imposible dimensionar el modelo o planificar su despliegue sin inspeccionar `config.json` de cada bundle.
- Arquitectura personalizada: requiere el codigo de `src/` y un entorno fijado con `uv sync --frozen`; no es compatible con motores de inferencia estandar.
- Riesgo de alucinacion: inherente a cualquier causal-LM, agravado por la falta de evaluacion publicada y por el posible sobreajuste de un entrenamiento academico de corpus limitado.
- Sesgos: no documentados; al desconocerse la composicion del dataset de entrenamiento no se pueden evaluar sesgos de genero, idioma o dominio.
- Repositorio con 0 descargas y 0 likes: sin validacion externa por parte de la comunidad.
- Multiples checkpoints en un solo repositorio: es facil cargar el bundle equivocado; conviene verificar la ruta y el SHA-256 antes de usarlo.
- Sin garantias de mantenimiento: el repositorio corresponde a una entrega academica con fecha de actualizacion de octubre de 2026.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Aryama/anlp-a2-m26
- Pythia-160M, checkpoint base de la parte 3: https://huggingface.co/EleutherAI/pythia-160m
- Modal, plataforma de GPUs L40S usada en el entrenamiento: https://modal.com
- uv, gestor de entorno bloqueado referenciado en la model card: https://docs.astral.sh/uv/

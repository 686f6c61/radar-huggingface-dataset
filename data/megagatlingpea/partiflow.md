# MegaGatlingPea/PartiFlow

## Resumen

PartiFlow es un modelo de diseno de peptidos basado en flow matching, desarrollado por el autor independiente MegaGatlingPea y publicado en Hugging Face junto con su repositorio de codigo en GitHub. A diferencia de los modelos de lenguaje, PartiFlow opera sobre estructuras tridimensionales de peptidos y proteinas: genera disenos de novo, realiza diseno guiado por motivos (motif design), docking, inverse folding y side-chain packing. El modelo se distribuye como un conjunto de checkpoints de PyTorch (formato `.ckpt`) que comparten un autoencoder comun.

El modelo se presenta en cuatro variantes especializadas: `partiflow` (diseno general de novo y por motivo), `partiflow-aux` (docking, inverse folding y empaquetamiento de cadenas laterales), `partiflow-dock` (especialista opcional en docking) y `partiflow-ss` (condicionamiento por estructura secundaria, topologia de andamiaje y puentes disulfuro). Todas ellas dependen del checkpoint `autoencoder.ckpt`. El repositorio incluye ademas un subconjunto de 80 ejemplos del dataset PepInter (64 de entrenamiento y 16 de validacion) con estructuras PDB originales y grafos atom37 preparados.

La relevancia de PartiFlow radica en su enfoque de flow matching aplicado al diseno generativo de peptidos, un area con creciente interes en descubrimiento de farmacos y biologia computacional. No obstante, se trata de un proyecto de investigacion con escasa trazabilidad publica: cero descargas, cero likes, licencia no especificada y sin resultados de benchmarks publicados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Flow matching sobre representaciones de autoencoder (VAE), orientada a estructuras de peptidos y proteinas |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo biologico, no linguistico) |
| Licencia | no disponible |
| Formato de pesos | checkpoints PyTorch (`.ckpt`) |
| Tamano del repositorio | 4.3 GB |
| Libreria | PyTorch |
| Fecha de creacion | 2026-11-12 |
| Ultima actualizacion | 2026-11-17 |

## Arquitectura y entrenamiento

PartiFlow combina un autoencoder (VAE) compartido con un modelo generativo de flow matching. El autoencoder proyecta estructuras tridimensionales de peptidos (representadas como grafos atom37) a un espacio latente, y el modelo de flow matching genera muestras en ese espacio condicionadas por la tarea: diseno de novo, diseno por motivo, docking, inverse folding, empaquetamiento de cadenas laterales o condicionamiento por estructura secundaria. Los checkpoints especializados (`partiflow-ss`, `partiflow-aux`, `partiflow-dock`) reutilizan el mismo autoencoder, lo que permite cambiar de tarea seleccionando el checkpoint adecuado con el flag `--ckpt`.

El entrenamiento se realizo sobre el dataset PepInter, un corpus de estructuras de peptidos y proteinas. La model card indica explicitamente que el conjunto completo de entrenamiento no se distribuye y que el subconjunto publicado (80 ejemplos) sirve unicamente para probar el flujo de entrenamiento VAE/FM, no para reproducir los resultados del articulo. No se especifica en la informacion disponible el numero de tokens, la composicion exacta del dataset, ni si se emplearon tecnicas de RLHF o DPO (poco probables en un modelo de esta naturaleza). Tampoco se detalla la innovacion tecnica concreta del flow matching mas alla de su aplicacion al diseno de peptidos.

## Capacidades

- Diseno de peptidos de novo: generacion de secuencias y estructuras nuevas sin condicionamiento externo.
- Diseno guiado por motivo (motif design): generacion de peptidos que incorporan un motivo estructural especifico.
- Docking: prediccion de la posesion de un peptido sobre una diana (checkpoint `partiflow-aux` y especialista `partiflow-dock`).
- Inverse folding: dada una estructura tridimensional, generar la secuencia de aminoacidos compatible.
- Side-chain packing: colocacion de cadenas laterales sobre un esqueleto dado.
- Condicionamiento por estructura secundaria, topologia de andamiaje y puentes disulfuro (checkpoint `partiflow-ss`).
- Trabajo con estructuras PDB y grafos atom37 preparados.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades linguisticas o multilingues, al no ser un modelo de lenguaje.

## Casos de uso

- Diseno de peptidos terapeuticos de novo: el modelo genera candidatos estructurales y secuenciales en el espacio latente del autoencoder, adecuado para explorar el espacio de peptidos bioactivos antes de sintesis y ensayo.
- Diseno guiado por motivo para inhibidores: permite fijar un motivo estructural conocido (por ejemplo, un epítopo de union) y generar peptidos que lo incorporen, util en el diseno racional de inhibidores peptidicos.
- Docking peptido-proteina: el checkpoint `partiflow-aux` o `partiflow-dock` predice la posesion de un peptido sobre una diana, lo que sirve para priorizar candidatos antes de simulaciones de dinamica molecular mas costosas.
- Inverse folding en pipelines de proteinas: dada una estructura de peptido obtenida por cristalografia o prediccion, el modelo genera secuencias compatibles para expresion recombinante o rediseno.
- Side-chain packing para refinamiento estructural: coloca cadenas laterales sobre esqueletos generados o experimentales, util en el refinamiento de modelos de baja resolucion.
- Diseno con restricciones topologicas: el checkpoint `partiflow-ss` permite condicionar por estructura secundaria, topologia de andamiaje o puentes disulfuro, adecuado para peptidos con requisitos de estabilidad conformacional.
- Prueba del flujo de entrenamiento VAE/FM: el subconjunto PepInter de 80 ejemplos permite validar la instalacion y el pipeline de entrenamiento antes de escalar a datos propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas comparativas (RMSD, success rate, TM-score u otras) ni referencias a un articulo con evaluacion cuantitativa.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio pesa 4.3 GB, lo que sugiere que el conjunto de checkpoints (autoencoder mas cuatro modelos) cabe holgadamente en GPUs de consumo, aunque no se especifica el consumo por checkpoint ni el pico de memoria durante inferencia.
- GPU recomendadas: no disponible. Por el tamano del repositorio, es plausible que funcione en GPUs consumer (RTX 3060/4060 en adelante), pero no hay confirmacion en la informacion proporcionada.
- Cabe en GPU consumer: probablemente si, dado el tamano del repositorio, pero no confirmado.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo). El despliegue se realiza mediante el CLI `partiflow` del repositorio de GitHub, que gestiona descarga de checkpoints y ejecucion de tareas.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Enfoque | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PartiFlow | Flow matching para diseno de peptidos | no disponible | no aplica | no disponible | Hugging Face + GitHub |
| Alternativas de diseno peptidico | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion suficiente para establecer una comparativa fiable con modelos de la misma categoria (por ejemplo, otros generadores de peptidos basados en difusion o flow matching). Se indica "no disponible".

## Limitaciones y advertencias

- Licencia no especificada: no se puede confirmar si el uso comercial esta permitido; es imprescindible contactar con el autor antes de cualquier uso en produccion.
- Proyecto sin traccion publica: cero descargas y cero likes en el momento de la consulta, sin evidencia de validacion por parte de la comunidad.
- Ausencia de benchmarks: no hay metricas publicadas que permitan evaluar la calidad de los disenos generados frente a alternativas.
- Dataset de entrenamiento no distribuido: el subconjunto PepInter publicado (80 ejemplos) no es representativo y no permite reproducir los resultados del articulo.
- Modelo de investigacion biologica: los disenos generados requieren validacion experimental (sintesis, ensayos in vitro/in vivo); no deben interpretarse como candidatos terapeuticos validados.
- Riesgo de sesgo en los datos de entrenamiento: al no detallarse la composicion de PepInter, se desconoce la cobertura estructural y la posible sobrerrepresentacion de ciertas familias de peptidos.
- Dependencia de un autoencoder compartido: un fallo o limitacion del autoencoder afecta a las cuatro variantes del modelo.
- Sin soporte linguistico ni de agentes: no es adecuado para tareas de texto, codigo o conversacion.
- Fecha de creacion futura (2026): conviene verificar la integridad y procedencia de los checkpoints antes de su uso.

## Enlaces

- Hugging Face: https://huggingface.co/MegaGatlingPea/PartiFlow
- Repositorio GitHub: https://github.com/MegaGatlingPea/PartiFlow
- Guia de entrenamiento: https://github.com/MegaGatlingPea/PartiFlow/blob/main/docs/commands/train.md
- Subconjunto PepInter: https://huggingface.co/MegaGatlingPea/PartiFlow/resolve/main/data/pepinter-subset.tar.xz

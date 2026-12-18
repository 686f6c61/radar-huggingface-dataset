# bobinamoe/bobinas

## Resumen

Bobinas es un LoRA de difusion para generacion de imagenes texto-a-imagen, publicado por el usuario bobinamoe en Hugging Face y disenado para representar al personaje "Bobina" (Queen of the Crash), una creacion original de Vibekilla (Kyle Allen Escue) vinculada al proyecto Bobina Council y a la comunidad bobina.moe. El repositorio se distribuye con la libreria diffusers y la plantilla `template:diffusion-lora`, con un peso de 7,8 GB y la palabra de activacion historica `BOBINA`.

El modelo se encuentra oficialmente retirado y sin mantenimiento: la model card declara explicitamente que el desarrollo ha cesado y redirige a `BobinaCouncil/Bobina-Anima-LoRA` como sustitucion oficial. El repositorio se conserva unicamente como referencia historica, identificado por el DOI 10.57967/hf/7876, y no concede derechos sobre el personaje ni sobre la marca BOBINA®.

Su relevancia actual es, por tanto, documental y de trazabilidad: sirve para entender el linaje de los LoRA de Bobina y como ejemplo de gestion de IP y retirada de pesos en el ecosistema Hugging Face, mas que como modelo recomendado para nuevos despliegues.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA de difusion (adaptador de bajo rango sobre un modelo base texto-a-imagen; modelo base no especificado) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo texto-a-imagen, no aplica ventana de contexto de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (los prompts de ejemplo estan en ingles) |
| Licencia | other (licencia propia del proyecto Bobina; uso no comercial permitido, uso comercial requiere licencia escrita del titular) |
| Formato de pesos | pesos compatibles con diffusers (safetensors no confirmado en la informacion disponible) |

## Arquitectura y entrenamiento

Se trata de un adaptador LoRA para modelos de difusion de generacion de imagenes, orientado a la representacion consistente de un unico personaje. La informacion disponible no detalla la arquitectura del modelo base subyacente, el rango del adaptador, la resolucion de entrenamiento ni el numero de pasos o imagenes utilizadas.

No se han publicado datos sobre el dataset de entrenamiento, la composicion del mismo, tecnicas de regularizacion o metodos de ajuste fino empleados. La model card unicamente documenta la palabra de activacion (`BOBINA`, con `bobina` como trigger oficial en el modelo sucesor) y varios prompts de ejemplo con imagenes de salida en la galeria del repositorio. El repositorio esta marcado como retirado y sin mantenimiento desde su publicacion.

## Capacidades

- Generacion de imagenes texto-a-imagen del personaje Bobina a partir de prompts en lenguaje natural.
- Personalizacion de estilo y escenas mediante prompts descriptivos (vestuario, entorno, accion).
- Consistencia de personaje gracias al entrenamiento LoRA sobre una identidad visual concreta.
- Integracion en pipelines de diffusers mediante la plantilla `template:diffusion-lora`.
- Soporte de parametros LoRA estandar (escala de adaptador) segun la implementacion de diffusers.
- No dispone de generacion de texto, razonamiento, codigo, tool calling, capacidades de agente, vision de entrada ni modo de razonamiento.
- Capacidades multilingues: no documentadas; los ejemplos de la model card estan en ingles.

## Casos de uso

- Generacion de arte conceptual del personaje: el LoRA permite producir variaciones de Bobina en distintas escenas (vestuario medieval, uniforme, situaciones cotidianas) manteniendo la identidad visual, util para ilustracion y desarrollo de lore.
- Creacion de material promocional para la comunidad: los miembros de Bobina Council pueden generar imagenes coherentes con el personaje para publicaciones, avatares o banners, siempre dentro del uso no comercial permitido.
- Prototipado de narrativa visual: guionistas y creadores pueden explorar escenas y expresiones del personaje antes de encargar arte final, reduciendo costes de iteracion.
- Investigacion sobre LoRA de personajes: el repositorio sirve como caso de estudio de adaptadores de bajo rango para identidades visuales unicas y de gestion de licencias e IP en modelos abiertos.
- Archivado y trazabilidad historica: al estar identificado por DOI, permite citar y reproducir la version original del LoRA en trabajos academicos o auditorias de linaje de modelos.
- Educacion sobre licencias de modelos: su model card es un ejemplo practico de retirada de pesos, redireccion a un modelo sucesor y delimitacion de derechos de marca para formacion en governance de IA.
- No se recomienda su uso en produccion comercial: el propio autor indica que el modelo esta retirado y que el uso comercial requiere licencia escrita del titular, por lo que cualquier despliegue profesional debe migrar al modelo oficial `BobinaCouncil/Bobina-Anima-LoRA`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Al tratarse de un LoRA de personaje para generacion de imagenes, no aplican benchmarks estandar de texto (MMLU, HumanEval, GSM8K) y la model card no incluye metricas cuantitativas de calidad de imagen (FID, CLIP score, evaluaciones humanas) ni comparaciones con otros adaptadores.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repositorio ocupa 7,8 GB, lo que sugiere pesos en precision alta o multiples ficheros, pero el consumo real depende del modelo base de difusion sobre el que se aplique el LoRA.
- GPU recomendadas: no disponible; para inferencia de difusion con LoRA se suelen emplear GPU con 8-24 GB de VRAM (RTX 3060/4090, A10, A100) en funcion de la resolucion y del modelo base.
- GPU de consumo: probablemente viable en GPU consumer de gama media-alta si el modelo base cabe en memoria, aunque no hay datos confirmados en la informacion proporcionada.
- Opciones de despliegue: diffusers (libreria declarada en el repositorio); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de difusion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Estado |
|---|---|---|---|---|---|---|
| bobinamoe/bobinas | LoRA de difusion (personaje Bobina) | no disponible | no aplica | no disponible | other (no comercial; comercial con licencia) | Retirado |
| BobinaCouncil/Bobina-Anima-LoRA | LoRA de difusion (sucesor oficial) | no disponible | no aplica | no disponible | Bobina LoRA Non-Commercial License | Activo y mantenido |
| Otros LoRA de personajes en Hugging Face | LoRA de difusion | variable | no aplica | variable | variable | Activos |

La comparativa se limita al linaje directo del proyecto, ya que no se dispone de datos cuantitativos para comparar con adaptadores de personaje de terceros. El sucesor oficial es la alternativa recomendada por el propio autor.

## Limitaciones y advertencias

- Modelo retirado y sin mantenimiento: el autor declara explicitamente que el desarrollo ha cesado y que este repositorio se conserva solo como referencia historica.
- Restricciones de licencia: el uso no comercial de fan esta permitido, pero cualquier uso comercial requiere una licencia escrita del titular (Kyle Allen Escue); la licencia `other` no concede derechos sobre el personaje ni sobre la marca BOBINA®.
- Riesgo de derechos de propiedad intelectual: el personaje, el arte, el modelo 3D y la marca BOBINA® (U.S. Reg. No. 8520243) son propiedad de Kyle Allen Escue; ni el DOI ni las descargas historicas constituyen abandono o dedicacion publica de derechos.
- Trigger obsoleto: la palabra de activacion `BOBINA` corresponde a la version antigua; el modelo oficial usa `bobina`.
- Sesgos y alucinacion visual: no hay documentacion sobre sesgos del adaptador ni sobre la fidelidad de generacion; como cualquier modelo de difusion, puede producir artefactos, incoherencias anatomicas o resultados no deseados.
- Idioma: los prompts de ejemplo estan en ingles y no se documenta soporte multilingue.
- Caveat para produccion: no debe desplegarse en entornos productivos; se debe migrar al modelo oficial `BobinaCouncil/Bobina-Anima-LoRA`.
- Contenido sensible: algunos prompts de ejemplo de la model card abordan tematicas belicas; los usuarios deben aplicar sus propias politicas de moderacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/bobinamoe/bobinas
- DOI del repositorio: https://doi.org/10.57967/hf/7876
- Modelo sucesor oficial: https://huggingface.co/BobinaCouncil/Bobina-Anima-LoRA
- Pagina oficial del proyecto: https://bobina.moe
- Pagina de propiedad intelectual: https://bobina.moe/ip

# CladeTeam/Ouroboros-1.2B-PETase

## Resumen

Ouroboros-1.2B-PETase es un conjunto de adaptadores LoRA bidireccionales publicados por CladeTeam para el modelo base Ouroboros-1.2B, orientados a la anotacion de proteinas y a la generacion de texto asociado a enzimas de la familia PETase, cutinasa y alfa/beta-hidrolasa. Acompana al trabajo titulado "Unifying protein de novo design and comprehension by bridging natural and molecular languages", que propone unir el diseno de proteinas de novo con la comprension de proteinas mediante la conexion de lenguajes naturales y moleculares. El artefacto incluye adaptadores de atencion para las ramas de proteina y de texto, lo que permite mapear en ambos sentidos entre secuencias de aminoacidos y descripciones en lenguaje natural.

El modelo no es autonomo: necesita el backbone completo Ouroboros-1.2B fijado a la revision `fde8fa25822c236e57dac7e7351ca474bdd49ef1`, con SHA256 `80a4630eea9465a833e550145b22bc4cc5655ea55b013522810802a64b9c5bb2`. El repositorio ocupa 0,9 GB y contiene dos subconjuntos de adaptadores, `p_t5_model/` y `t_t5_model/`, cada uno con `adapter_config.json` y `adapter_model.safetensors`, ademas de `ouroboros_adapter.json`, `release.json` y `SHA256SUMS`. Por su volumen de parametros (1,2B en el backbone, LoRA de rango 64 en los adaptadores) y su contexto de entrenamiento de 512 tokens, es un modelo especializado en tareas de proteina-lenguaje mas que un modelo generalista.

Es relevante ahora porque ejemplifica un patron emergente en IA cientifica: adaptadores pequenos y reentrenables sobre un backbone unico que habilitan tareas concretas de biologia computacional (anotacion funcional, generacion de secuencias candidatas) sin reentrenar el modelo completo. Conviene subrayar, no obstante, que el propio autor advierte de que las comprobaciones de sintaxis de aminoacidos, composicion o vecindad en entrenamiento no acreditan actividad degradadora de PET; esto requiere validacion bioquimica experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA bidireccional sobre backbone Ouroboros-1.2B (adaptadores de atencion q/k/v/o) |
| Parametros totales | 1,2B en el backbone Ouroboros-1.2B; parametros del adaptador no disponibles |
| Parametros activos | No es MoE; no aplica |
| Longitud de contexto | 512 tokens (usados en entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (en), segun metadatos del repositorio |
| Licencia | no disponible |
| Formato de pesos | Safetensors (adapter_model.safetensors en p_t5_model/ y t_t5_model/) |

## Arquitectura y entrenamiento

El artefacto no define una arquitectura nueva: son adaptadores LoRA bidireccionales montados sobre el backbone Ouroboros-1.2B. Segun la model card, se entrena con dos conjuntos de adaptadores de atencion q/k/v/o con rango 64, alpha 128 y dropout 0,1, aplicados a las ramas de proteina y de texto. El directorio `p_t5_model/` contiene la configuracion del adaptador proteina y `t_t5_model/` la del texto; `ouroboros_adapter.json` identifica el backbone requerido. La direccion del adaptador se selecciona en la CLI (`--lora-direction prot2text`, por ejemplo, para anotacion de proteinas).

El entrenamiento usa 55.810 pares secuencia-descripcion distribuidos en tres niveles: PETase, cutinasa y alfa/beta-hidrolasa, con tres epocas y objetivos de igual peso proteina-a-texto y texto-a-proteina. El optimizador es AdamW con learning rate 5e-4, 5% de warmup y decaimiento lineal, tamano de batch efectivo 64, contexto de 512 tokens y precision mixta BF16. La model card advierte de un comportamiento observado: con beam sampling, el prompt amplio del nivel 3 (alfa/beta-hidrolasa) puede generar secuencias muy repetitivas que alcanzan el limite de longitud; en una comprobacion pequena, el muestreo puro mostro menos fallos de este tipo. No se indica uso de RLHF, DPO ni otros metodos de alineacion.

## Capacidades

- Anotacion de proteinas a texto (prot2text): obtencion de descripciones funcionales y textuales a partir de una secuencia de aminoacidos.
- Generacion de texto a proteina (text2prot): propuesta de secuencias a partir de descripciones funcionales, dentro del dominio PETase/cutinasa/alfa/beta-hidrolasa.
- Adaptadores bidireccionales: soporta ambos sentidos mediante seleccion de `--lora-direction`.
- Dominio reducido a tres niveles funcionales (PETase, cutinasa, alfa/beta-hidrolasa); no se documentan capacidades fuera de ese ambito.
- Tareas adicionales (razonamiento, codigo, matematicas, vision, tool calling, agentes, modo thinking) no documentadas en la informacion disponible.
- Capacidades multilingues: unicamente ingles, segun los metadatos.

## Casos de uso

- Anotacion funcional de secuencias en pipelines de metagenomica: dado un conjunto de secuencias de hidrolasas candidatas, el adaptador de prot2text puede generar descripciones que ayuden a triage inicial de candidatos en familia PETase/cutinasa antes de ensayos experimentales; es adecuado porque se entreno sobre 55.810 pares especificos de ese dominio.
- Priorizacion de candidatos a partir de descripciones: con text2prot, un investigador puede generar secuencias propuestas a partir de una descripcion funcional ("hidrolasa de PET con motivo activo X") y usarlas como conjunto de partida en cribados in silico; el adaptador esta alineado con esta direccion del entrenamiento.
- Enriquecimiento de fichas de proteinas en bases de datos internas: el adaptador puede reducir el coste de anotar manualmente familias bien caracterizadas (alfa/beta-hidrolasas) en catalogos propios, con revision humana posterior.
- Generacion de descripciones en lenguaje natural para interfaces de busqueda semantica de proteinas: al mapear secuencia a texto, el adaptador habilita indexar y recuperar secuencias mediante texto en un catalogo biologico.
- Exploracion de espacio de diseno en hidrolasas: usado en la fase de ideacion de variantes a partir de descripciones, el adaptador permite generar un repertorio amplio que despues se filtra con criterios estructurales o de dinamica molecular.
- Benchmarking interno de modelos de proteina-lenguaje: como adaptador pequeno sobre un backbone fijo, sirve para comparar configuraciones LoRA (rango 64, alpha 128, 0,1 de dropout) sobre el mismo backbone, controlando el resto de variables.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no reporta metricas numericas de evaluacion (por ejemplo, exactitud de anotacion, scores de perplexidad o tasas de generacion valida). Si se indica un hallazgo cualitativo: con beam sampling el prompt del nivel 3 puede producir secuencias repetitivas que alcanzan el limite de longitud, con menos fallos en muestreo puro en una comprobacion reducida.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Como referencia aproximada por tamano del backbone (1,2B parametros), la inferencia en BF16 rondaria los 2,4 GB solo para pesos, mas memoria de activaciones y contexto; las estimaciones exactas no se han publicado.
- GPU recomendadas: no disponibles en la informacion proporcionada. No hay recomendaciones del autor sobre modelos como A100, H100 o RTX 4090.
- Encaje en GPU de consumo: probable en tarjetas con 8 GB o mas en BF16 o FP16 por el tamano del backbone (1,2B), pero la model card no lo confirma.
- Opciones de despliegue: el artefacto no se ejecuta con un `AutoModel` de Transformers sin configurar; requiere el runtime propio Ouroboros (`python -m pip install -e .`, `python scripts/download_weights.py --model Ouroboros-1.2B-PETase`, `./quickstart.sh petase --output outputs/petase.json`). No se documentan vLLM, llama.cpp, Ollama ni TGI para este artefacto.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones comparables de alternativas en la informacion proporcionada, por lo que no es posible construir una comparativa cuantitativa. Los elementos estructurales comparables disponibles son:

| Modelo | Backbone | Tamano | Contexto | Dominio | Licencia |
|---|---|---|---|---|---|
| Ouroboros-1.2B-PETase | Ouroboros-1.2B | 1,2B + LoRA (rango 64) | 512 | PETase/cutinasa/alfa-beta-hidrolasa | no disponible |
| Ouroboros-1.2B (base) | — | 1,2B | no disponible | generalista sobre Ouroboros | no disponible |

Otras alternativas de la misma categoria (modelos de proteina-lenguaje o adaptadores de anotacion) no aparecen en la informacion suministrada: no disponible.

## Limitaciones y advertencias

- No es autonomo: los adaptadores no pueden ejecutarse solos ni a traves de un `AutoModel` de Transformers sin configurar; requieren el backbone Ouroboros-1.2B en la revision fijada y el runtime Ouroboros.
- Actividad biologica no demostrada: la model card advierte explicitamente de que las comprobaciones de generacion, sintaxis de aminoacidos, composicion y vecindad en entrenamiento no establecen actividad degradadora de PET; se necesita evaluacion bioquimica experimental.
- Repeticion y limite de longitud: con beam sampling, el prompt del nivel 3 (alfa/beta-hidrolasa) puede generar secuencias altamente repetitivas que alcanzan el limite de tokens; en una comprobacion pequena, el muestreo puro tuvo menos fallos.
- Dominio limitado: los tres niveles cubiertos (PETase, cutinasa, alfa/beta-hidrolasa) circunscriben las capacidades; no hay evidencia de generalizacion fuera de ese ambito.
- Contexto corto: 512 tokens en entrenamiento; no se documenta capacidad de contexto extendido.
- Idioma: solo ingles segun metadatos del repositorio.
- Licencia no disponible: no se especifica licencia en los metadatos de Hugging Face ni en la model card, por lo que el uso comercial es incierto y requiere consulta al autor.
- Sesgos conocidos: no documentados; la model card no reporta analisis de sesgos.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; al ser un modelo generativo aplicado a secuencias, las salidas deben considerarse hipotesis y no anotaciones verificadas.

## Enlaces

- Hugging Face: https://huggingface.co/CladeTeam/Ouroboros-1.2B-PETase
- Backbone Ouroboros-1.2B: https://huggingface.co/CladeTeam/Ouroboros-1.2B
- Runtime Ouroboros (GitHub): https://github.com/CladeTeam/ouroboros
- Paper de referencia: "Unifying protein de novo design and comprehension by bridging natural and molecular languages" (referenciado en la model card; no se proporciona URL en la informacion disponible)
- Repositorios, demos y blogs adicionales: no disponible en la informacion proporcionada.

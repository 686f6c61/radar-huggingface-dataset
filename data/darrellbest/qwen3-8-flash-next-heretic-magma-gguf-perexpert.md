# darrellbest/Qwen3.8-Flash-Next-heretic-Magma-GGUF-PerExpert

## Resumen

Qwen3.8-Flash-Next-heretic-Magma-GGUF-PerExpert es una cuantizacion comunitaria en formato GGUF del modelo abliterado trohrbaugh/Qwen3.8-Flash-Next-heretic-2, que a su vez deriva de Qwen/Qwen3.8-Flash-Next (Alibaba/Qwen) tras aplicar la herramienta Heretic en un fork personalizado (v1.3.0+custom). El autor de esta publicacion, darrellbest, no modifica los pesos mas alla de la cuantizacion: su aportacion es un esquema de asignacion de bits por experto (PerExpert) calibrado con una imatrix propia del modelo heretico, orientado a cargas de trabajo de codigo y agentes.

El modelo conserva la arquitectura Mixture-of-Experts del original, con 176.943.899.520 parametros totales (unos 177 mil millones) y una tabla n-gram PLE de 102 GB que se mantiene byte-identica al modelo base. La relevancia de esta ficha es doble: por un lado documenta una tecnica experimental de cuantizacion no uniforme por experto; por otro, advierte de que se trata de un modelo abliterado, es decir, con las capas de rechazo desactivadas en parte, lo que cambia radicalmente su perfil de seguridad respecto al original.

La publicacion tiene un alcance muy limitado (24 descargas, 0 likes) y se autodeclara experimental. El autor senala explicitamente que una asignacion por proxy de imatrix no supero al 4-bit uniforme en su prueba de KLD sobre el modelo base, por lo que el valor del repositorio es mas de investigacion que de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) transformer con atencion lineal hibrida y tabla n-gram PLE; derivada de Qwen3.8-Flash-Next |
| Parametros totales | 176.943.899.520 (aprox. 177 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con asignacion PerExpert de 2 a 8 bits por proyeccion de experto, almacenada en contenedor Q8_0; imatrix propia del modelo heretico |
| Idiomas soportados | no disponible |
| Licencia | Qwen Community License 1.0 (etiquetada como `other` / `qwen-community-1.0` en el repo) |
| Formato de pesos | GGUF (6 shards; el shard 3 contiene la tabla n-gram BF16 de 102 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen3.8-Flash-Next original: un transformer MoE con 512 expertos enrutados por capa, tres proyecciones por experto y 48 capas, ademas de una tabla n-gram PLE (probabilistic lookup embedding) de 102 GB y una cabeza MTP (multi-token prediction). El autor confirma que la tabla PLE y la cabeza MTP son byte-identicas al original en los 128 shards comparados, de modo que la unica alteracion respecto al modelo de Qwen es la abliteracion aplicada por trohrbaugh.

La abliteracion de Heretic afecta a 26 tensores de un total no especificado: las proyecciones `down_proj` de expertos y expertos compartidos de las capas 31-35, y las proyecciones de salida de atencion (`o_proj` y `out_proj` de atencion lineal) de las capas 32-47. El resto de tensores es byte-identico al original. Sobre esa base, darrellbest aplica una cuantizacion no uniforme: cada una de las 512 x 3 x 48 proyecciones de experto recibe un ancho de bits entre 2 y 8, elegido mediante un algoritmo greedy global que maximiza la reduccion de error por byte, ponderando por la cuota de enrutamiento del experto y usando los cuantizadores nativos de llama.cpp con los pesos de columna de la imatrix heretica. El total de bytes de expertos se mantiene igual que en un Q4 uniforme, pero se almacena en contenedor Q8_0 para que cargue en llama.cpp estandar; la forma compacta real requiere el ecosistema Magma. No se dispone de informacion sobre el dataset de entrenamiento original (numero de tokens, composicion, fases de RLHF/DPO).

## Capacidades

- Generacion de texto conversacional multi-turno, con soporte de modo conversacional declarado en los tags del repo.
- Razonamiento en modo thinking, con un modo `xhigh` documentado en la tabla de evaluacion del autor.
- Generacion de codigo y uso en agentes: la cuantizacion se calibro explicitamente para cargas de codigo y agentes.
- Tool calling y function calling: no disponible en la informacion proporcionada (no se confirma ni se descarta).
- Capacidades multilingues: no disponible.
- Capacidad de "no thinking": el modelo puede responder sin activar el razonamiento extendido, segun la tabla de refusals del autor.
- Comportamiento abliterado: responde a peticiones daninas con mucha mas frecuencia que el original (1 rechazo de 100 en la prueba del autor).

## Casos de uso

- Investigacion sobre cuantizacion no uniforme: el repositorio sirve para reproducir y auditar el esquema PerExpert, comparando la asignacion de bits por experto con un Q4 uniforme sobre la misma base heretica.
- Evaluacion de seguridad de modelos abliterados: util para medir la tasa de cumplimiento de peticiones daninas (el autor reporta 1/100 rechazos) y para construir filtros externos en pipelines de moderacion.
- Generacion de codigo en entornos controlados: al estar calibrado para codigo y agentes, puede usarse en tareas de autocompletado o refactorizacion dentro de un sandbox, con revision humana obligatoria.
- Experimentos de agentes multi-paso: el modo thinking permite cadenas de razonamiento largas; util para prototipos de agentes que requieran planificacion, siempre con supervision.
- Analisis de textos tecnicos y documentacion: con 177 mil millones de parametros totales y arquitectura MoE, adecuado para resumir o extraer informacion de corpus extensos, sujeto a verificacion.
- Benchmarking de infraestructura llama.cpp: util para medir latencia y throughput de un MoE de este tamano en GPU de gama alta y validar la carga de shards con tabla n-gram de 102 GB.
- Pruebas de robustez frente a jailbreaks: como modelo ya abliterado, sirve de linea base para comparar la eficacia de defensas externas.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| KLD mediana (held-out, codigo/agente) | 0,0074 |
| KLD media | 0,178 |
| Top-1 agreement | 88,6% |
| KL primer token vs base (mediana / media) | 0,0263 / 0,114 |
| Rechazos (compatible con Heretic) | 1/100 |
| Rechazos en modo no thinking | 0 |
| Rechazos en modo thinking (xhigh) | 26 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las metricas anteriores son de fidelidad de cuantizacion y de comportamiento de rechazo, medidas por el autor contra el Q8_0 heretico con tabla BF16.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 236,2 GB en total; sin la tabla n-gram, el autor indica 134 GB para los pesos cuantizados. La tabla PLE BF16 anade 102 GB. Se necesita por tanto un sistema con al menos 236 GB de memoria combinada (VRAM + RAM) para cargar los seis shards completos.
- GPU recomendadas: no cabe en ninguna GPU de consumo. Requiere configuraciones multi-GPU de centro de datos (A100 80 GB, H100 80 GB, H200) o un servidor con suficiente RAM del sistema para offload parcial.
- GPU de consumo: no es viable en RTX 4090, 3090 ni similares por el tamano del modelo y de la tabla n-gram.
- Opciones de despliegue: llama.cpp en version estandar (el contenedor Q8_0 garantiza compatibilidad); el ecosistema Magma es necesario para la forma compacta por experto. No se confirma soporte en vLLM, TGI u Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Este modelo (PerExpert) | 177 mil millones | no disponible | GGUF PerExpert 2-8 bits en Q8_0 | Qwen Community 1.0 | Experimental, 24 descargas |
| trohrbaugh/Qwen3.8-Flash-Next-heretic-2 | 177 mil millones | no disponible | BF16 (modelo base heretico) | Qwen Community 1.0 | Fuente de la abliteracion |
| Qwen/Qwen3.8-Flash-Next | 177 mil millones | no disponible | BF16 y cuantizaciones oficiales | Qwen Community 1.0 | Modelo original con rechazos intactos |

No se dispone de datos de rendimiento comparativo entre estas variantes mas alla de las metricas de KLD y rechazos reportadas por el autor.

## Limitaciones y advertencias

- Modelo abliterado: cumple peticiones daninas con mucha mas frecuencia que el original (1 rechazo de 100 en la prueba del autor). No es apto para uso publico sin filtros externos de moderacion.
- Cuantizacion experimental: el propio autor indica que una asignacion por proxy de imatrix no supero al 4-bit uniforme en su prueba de KLD sobre el modelo base; el repositorio se publica como caracteristica de Magma y para experimentos, no como garantia de calidad.
- Sesgos: no documentados en la informacion disponible; al derivar de un modelo abliterado, es probable que los sesgos del original se amplifiquen en respuestas sin rechazo.
- Riesgo de alucinacion: no cuantificado en la informacion disponible.
- Idiomas y contexto: no disponibles; no se puede confirmar cobertura multilingue ni longitud de ventana.
- Licencia: Qwen Community License 1.0. Un producto con mas de 100 millones de usuarios activos mensuales o 20 millones de dolares de ingresos mensuales debe mostrar el nombre del modelo; un negocio de Model-as-a-Service o AI Work Assistant requiere licencia separada de Qwen antes del uso comercial. El texto de `LICENSE` prevalece sobre el resumen.
- Compatibilidad: la forma compacta por experto requiere Magma; el repo solo carga en llama.cpp estandar porque se almacena como Q8_0, lo que anula parte del ahorro de espacio.
- Madurez: 24 descargas y 0 likes; sin validacion independiente de las metricas del autor.
- No afiliado a Qwen, Alibaba ni a los autores de Heretic.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/darrellbest/Qwen3.8-Flash-Next-heretic-Magma-GGUF-PerExpert
- Modelo base heretico: https://huggingface.co/trohrbaugh/Qwen3.8-Flash-Next-heretic-2
- Modelo original: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Tablas n-gram alternativas: https://huggingface.co/darrellbest/Qwen3.8-Flash-Next-heretic-Magma-NgramTable
- Heretic (herramienta de abliteracion): https://github.com/p-e-w/heretic
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Magma: enlace no publico en el momento de la ficha (el autor indica "link when public")

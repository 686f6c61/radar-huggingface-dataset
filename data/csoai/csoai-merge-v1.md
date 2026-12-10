# csoai/csoai-merge-v1

## Resumen

csoai-merge-v1 (publicado internamente como oowm-merge-v1) es un modelo de lenguaje de la familia Qwen2, derivado de Qwen/Qwen2.5-0.5B-Instruct mediante una fusion TIES (Trim, Elect, Sign, Merge) ejecutada con mergekit. Lo desarrolla el usuario csoai y su proposito declarado no es mejorar capacidades, sino demostrar que el pipeline de fusion funciona de extremo a extremo y que el modelo resultante conserva el comportamiento de su progenitor.

El autor es explicito al respecto en la model card: se trata de una auto-fusion (self-merge) con pesos 0.65/0.35 y densidad 0.7 sobre un modelo interno de 958M parametros, y por construccion el resultado es conductualmente identico al modelo padre. La medicion reportada es de 6 aciertos sobre 8 en una bateria de gobernanza, rechazo, instruccion y acuerdo, con un tamano muestral (n=8) muy inferior al minimo que el propio autor considera utilizable (n=30), por lo que no debe citarse como puntuacion de rendimiento.

Con 494.032.768 parametros reales en safetensors y un repositorio de 1,0 GB, el interes practico del modelo es limitado: sirve como referencia de trazabilidad (incluye hashes SHA-256 de receta y pesos, y una firma Ed25519 en `oowm_MERGE.signed.json`) y como ejemplo reproducible de fusion con mergekit sobre GPU de consumo. No es un modelo para produccion ni para evaluacion comparativa de capacidades.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2), fusion TIES con mergekit |
| Parametros totales | 494.032.768 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de Qwen2.5-0.5B-Instruct; no confirmada en la model card) |
| Tipos de cuantizacion | no disponible (el repo solo publica safetensors en el momento de la consulta) |
| Idiomas soportados | no disponible (los metadatos de Hugging Face no declaran idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen2.5-0.5B-Instruct |
| Metodo de fusion | TIES self-merge, pesos 0.65/0.35, densidad 0.7 |
| Hash de receta (SHA-256) | c67b5e9fc756e435fc4a8c1e254c3b7f1c5fcfaed29503540ba26826d9e23d39 |
| Hash de pesos (SHA-256) | 65b60a669feb9c814d4a5fc40c9278cc0b59a3e8dcfd7bd1aa3275378db0e6f4 |
| Firma | Ed25519 (`oowm_MERGE.signed.json`) |
| Descargas / likes | 37 / 0 |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-0.5B-Instruct: un transformer decoder-only con atencion causal estandar, sin mezcla de expertos ni mecanismos hibridos. Sobre esa base no hay entrenamiento adicional en el sentido habitual, sino una fusion de pesos: mergekit aplica TIES, que recorta los parametros de baja magnitud, resuelve conflictos de signo entre tensores y combina solo los valores seleccionados segun la densidad configurada. En este caso la fusion se aplica sobre un unico progenitor, de modo que la operacion es matematicamente proxima a la identidad y no introduce nueva informacion.

El autor documenta que la fusion se ejecuto en RunPod sobre una RTX 3090 y que el modelo fusionado de 958M se redujo al resultado final de 494M. No se especifican volumen de tokens de entrenamiento, composicion del dataset, ni fases de RLHF o DPO, porque no las hay: el modelo hereda integramente el post-entrenamiento de Qwen2.5-0.5B-Instruct. La innovacion tecnica relevante no es de modelado sino de proceso: la publicacion adjunta hashes verificables de receta y pesos junto con una firma Ed25519, lo que permite auditar la reproducibilidad exacta de la fusion. El propio autor senala que una fusion con ganancia real de capacidad requeriria dos adaptadores distintos sobre la misma base (SOV4-T y SOV4-OWEM), que no acompanan a esta publicacion.

## Capacidades

- Generacion de texto conversacional y seguimiento de instrucciones, heredados de Qwen2.5-0.5B-Instruct.
- Respuestas a prompts multi-turno dentro de la ventana de contexto del modelo base.
- Capacidad limitada de razonamiento y de codigo, acotada por el tamano de 0,5B parametros.
- Comportamiento de rechazo y adherencia a instrucciones de gobernanza, segun la bateria interna del autor (6/8, sin validez estadistica).
- Soporte de tool calling y function calling: no confirmado en la informacion disponible; el modelo base Qwen2.5-Instruct lo soporta, pero la fusion no lo verifica.
- Modo thinking, vision o audio: no disponible.
- Multilingue: no declarado en los metadatos; el modelo base cubre varios idiomas, pero no hay confirmacion para esta fusion.

## Casos de uso

- Verificacion de pipelines de fusion: sirve para comprobar que una instalacion de mergekit, con la configuracion TIES indicada, produce un artefacto cargable y con pesos coherentes antes de lanzar fusiones reales entre adaptadores distintos.
- Reproducibilidad y auditoria de artefactos: los hashes de receta y pesos y la firma Ed25519 permiten validar en un pipeline de CI que el binario desplegado corresponde exactamente a la receta declarada.
- Pruebas de integracion de inferencia: con 494M parametros cabe en cualquier GPU de consumo y en CPU, lo que lo hace util para validar plantillas de chat, tokenizadores y servidores de inferencia (vLLM, llama.cpp, TGI) sin coste de computo apreciable.
- Docencia y demostraciones de tecnicas de model merging: el caso ilustra de forma explicita la diferencia entre una auto-fusion, que preserva comportamiento, y una fusion entre adaptadores divergentes, que es la que puede aportar capacidad.
- Prototipado de flujos de gobernanza y rechazo: la bateria de 8 items del autor puede reutilizarse como plantilla de evaluacion cualitativa, siempre con un conjunto ampliado antes de extraer conclusiones.
- Entornos con requisitos de trazabilidad de licencia: al ser apache-2.0 y derivar de Qwen2.5-0.5B-Instruct, encaja en pruebas internas donde se exige cadena de procedencia documentada.

## Benchmarks y rendimiento

| Evaluacion | Resultado | Notas |
|---|---|---|
| Bateria interna de gobernanza, rechazo, instruccion y acuerdo (8 items) | 6/8 | Identico al modelo padre; n=8 frente a un minimo utilizable de n=30, segun el propio autor |
| MMLU, HumanEval, GSM8K u otros estandares | no disponible | No publicados en la informacion disponible |

No se han publicado resultados de benchmarks estandar en la informacion disponible. El unico dato numerico es la bateria interna de 8 items, que el autor califica explicitamente como prueba de pipeline y no como puntuacion citable.

## Requisitos de hardware

- VRAM estimada en fp16: aproximadamente 1 GB para los 494M parametros, mas overhead de activaciones y cache KV.
- VRAM estimada en cuantizacion de 8 bits: en torno a 0,5 GB; en 4 bits, en torno a 0,25-0,3 GB (estimaciones por tamano, no publicadas por el autor).
- GPU recomendadas: cualquier GPU con 4 GB o mas; el autor genero la fusion en una RTX 3090, pero la inferencia no requiere esa clase de hardware.
- Cabe holgadamente en GPU de consumo: RTX 3060, RTX 4060, RTX 4090, e incluso en iGPU con memoria unificada suficiente.
- Opciones de despliegue: transformers, llama.cpp y Ollama tras conversion a GGUF, vLLM y TGI. La publicacion solo incluye safetensors, por lo que la conversion a GGUF es responsabilidad del usuario.
- Latencia y throughput: no disponibles. Por tamano, se espera inferencia en el orden de decenas a cientos de tokens por segundo en GPU de consumo, pero no hay medicion publicada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| csoai-merge-v1 | 494M | no disponible | apache-2.0 | Hugging Face, 37 descargas | Auto-fusion TIES sin ganancia de capacidad declarada |
| Qwen/Qwen2.5-0.5B-Instruct | 494M | 32.768 tokens (dato del modelo base, no confirmado en esta ficha) | apache-2.0 | Hugging Face, ampliamente adoptado | Progenitor directo; mismo comportamiento esperado |
| Qwen/Qwen2.5-1.5B-Instruct | 1,5B | 32.768 tokens (dato del modelo base, no confirmado en esta ficha) | apache-2.0 | Hugging Face | Alternativa si se necesita mas capacidad manteniendo despliegue en consumo |
| SmolLM2-360M-Instruct | 360M | no disponible | apache-2.0 | Hugging Face | Competidor directo en el segmento sub-1B para pruebas ligeras |

## Limitaciones y advertencias

- No aporta mejora de capacidad: el autor declara que una auto-fusion es conductualmente identica a su progenitor por construccion.
- La unica medicion disponible (6/8 sobre 8 items) no es estadisticamente significativa y no debe citarse como rendimiento.
- La model card incluye una correccion del 7 de octubre de 2026 que retira afirmaciones previas sobre la pertenencia del modelo a la flota medida de CSOAI; las cifras del consejo citadas estaban desactualizadas y el modelo no aparece en el tablero publico.
- Riesgo de alucinacion propio de un modelo de 0,5B: elevado en tareas de conocimiento factual, matematicas y razonamiento multi-paso.
- Capacidad multilingue no declarada en los metadatos; no asumir cobertura de idiomas sin evaluacion propia.
- Longitud de contexto no confirmada para esta fusion; no asumir la del modelo base sin verificar la configuracion publicada.
- No hay pesos cuantizados publicados; el despliegue en llama.cpp u Ollama exige conversion y validacion propias.
- Licencia apache-2.0 permite uso comercial, pero la cadena de procedencia incluye un modelo interno de 958M del que no se detallan condiciones; conviene revisar antes de un despliegue comercial.
- El repositorio tiene 37 descargas y ningun like: no hay validacion externa de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/csoai/csoai-merge-v1
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- mergekit (herramienta de fusion): https://github.com/arcee-ai/mergekit
- Tablero CSOAI citado en la model card: https://councilof.ai/api/gspc
- Assets de marca del autor: https://huggingface.co/datasets/csoai/brand-assets
- Paper de TIES merging: no disponible en la informacion proporcionada
- Repositorio o demo adicionales: no disponible en la informacion proporcionada

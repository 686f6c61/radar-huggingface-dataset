# bisectgroup/NovoMolGen_qwen3_5m_selfies_atomwise_955ca157

## Resumen

NovoMolGen es una familia de modelos de lenguaje quimico preentrenados orientados a la generacion de moleculas, desarrollada por el grupo bisectgroup. Este checkpoint concreto, `NovoMolGen_qwen3_5m_selfies_atomwise_955ca157`, emplea la arquitectura Qwen3 con aproximadamente 5,65 millones de parametros totales y se ha entrenado sobre representaciones SELFIES (Self-Referencing Embedded Strings) con tokenizacion atomwise, un formato que garantiza la validez sintactica de las moleculas generadas.

El modelo se entrena bajo parametrizacion muP (maximal-update parameterization) con anchura base `d_base = 384`. Para este checkpoint, cuya dimension de modelo es `d_model = 192`, el multiplicador de readout de logits es `logit_mult = 384 / 192 = 2`. Esto implica que la carga mediante `AutoModelForCausalLM` sin aplicar dicho multiplicador produce temperaturas efectivas incorrectas, por lo que debe utilizarse la funcion `load_novomolgen`, que instala el hook de escalado de readout automaticamente.

Su relevancia radica en que demuestra la aplicacion de tecnicas de parametrizacion muP a dominios cientificos especializados (generacion molecular) con modelos de escala muy reducida, lo que permite experimentacion rapida y despliegue en hardware muy modesto. La licencia Apache 2.0 facilita su adopcion en entornos academicos e industriales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) |
| Parametros totales | 5.649.408 (aproximadamente 5,65 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (dominio quimico, representaciones SELFIES) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3, un transformer decoder-only con atencion causal estandar. Con 5,65 millones de parametros y una dimension de modelo `d_model = 192`, se trata de un checkpoint de escala muy reducida disenado para tareas de generacion de cadenas SELFIES con tokenizacion atomwise (cada atomo o token quimico se representa de forma individual). El entrenamiento se realiza bajo parametrizacion muP con anchura base `d_base = 384`, lo que permite transferir hiperparametros entre anchuras de modelo sin reajuste extensivo.

El detalle tecnico mas relevante es el escalado de readout: los logits deben multiplicarse por `384 / d_model = 2` antes del muestreo. La funcion `load_novomolgen` del repositorio instala automaticamente un hook que aplica este factor, evitando el error de temperatura efectiva que se produce al cargar el modelo con `AutoModelForCausalLM` directamente. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de moleculas en formato SELFIES con tokenizacion atomwise, garantizando validez sintactica de las cadenas generadas.
- Modelado de lenguaje autoregresivo sobre secuencias quimicas.
- Compatible con la libreria `transformers` y con text-generation-inference (tags `text-generation-inference` y `endpoints_compatible`).
- Soporte de parametrizacion muP con escalado de readout configurable mediante `load_novomolgen`.
- Capacidades de tool calling, agentes, vision, audio o razonamiento multi-paso: no disponibles en la informacion proporcionada.
- Capacidades multilingues: no disponibles (el dominio es quimico, no lenguaje natural).

## Casos de uso

- Generacion de librerias moleculares virtuales: el modelo puede muestrear cadenas SELFIES validas para construir bases de datos de moleculas candidatas en procesos de cribado virtual, aprovechando que SELFIES garantiza validez sintactica sin necesidad de filtros posteriores costosos.
- Filtrado y priorizacion en descubrimiento de farmacos: integrado en pipelines de generacion y evaluacion, el modelo propone estructuras que luego se puntuan con predictores de propiedades (ADME, toxicidad) para reducir el espacio de busqueda.
- Aumento de datos en quimioinformatica: generar moleculas sinteticas para equilibrar datasets de entrenamiento de modelos predictivos de propiedades, especialmente en clases quimicas poco representadas.
- Experimentacion academica con muP: por su escala reducida (5,65 M de parametros), sirve como banco de pruebas para estudiar tecnicas de parametrizacion muP, escalado de readout y transferencia de hiperparametros en dominios cientificos.
- Prototipado rapido en entornos con recursos limitados: al caber en CPU o en GPUs consumer de gama baja, permite iterar sobre pipelines de generacion molecular sin infraestructura dedicada.
- Generacion condicionada en pipelines de optimizacion molecular: combinado con tecnicas de muestreo guiado o filtrado, puede emplearse en bucles de optimizacion de propiedades donde se generan y evaluan candidatos iterativamente.
- Educacion y demostraciones: su tamano minimo y licencia permisiva lo hacen adecuado para talleres y cursos sobre modelos de lenguaje aplicados a quimica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (5,65 M de parametros en fp32 ocupan aproximadamente 22 MB de pesos); en la practica, el cuello de botella sera el tokenizador y el overhead de runtime.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM es suficiente; tambien es viable en CPU.
- Cabe en GPU consumer: si, en cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) e incluso en GPUs integradas.
- Opciones de despliegue: `transformers` con `load_novomolgen` (obligatorio para el escalado muP correcto), text-generation-inference (segun tags del Hub), y despliegue via endpoints compatibles. No se menciona soporte explicito de llama.cpp, Ollama o vLLM.
- Latencia y throughput estimados: no disponibles. Dado el tamano minimo del modelo, se espera latencia muy baja, pero no hay cifras publicadas.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. Como referencia generica de la categoria, los modelos de generacion molecular basados en SELFIES suelen tener escalas entre millones y cientos de millones de parametros, pero no se aportan datos concretos de alternativas para comparar parametros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Carga incorrecta sin muP: muestrear directamente con `AutoModelForCausalLM` sin aplicar `logit_mult = 2` produce temperaturas efectivas erroneas. Es obligatorio usar `load_novomolgen`.
- Sesgos conocidos: no disponibles en la informacion proporcionada; al entrenarse sobre datasets quimicos, heredara los sesgos de composicion de dichos datos.
- Riesgo de alucinacion: como todo modelo generativo, puede producir moleculas sintacticamente validas (SELFIES) pero quimicamente inestables o no sintetizables; se requiere validacion posterior.
- Limitaciones de contexto o idioma: la longitud de contexto no esta documentada; el dominio es quimico (SELFIES), no lenguaje natural multilingue.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin garantias; revisar obligaciones de notificacion de cambios.
- Caveats para produccion: el checkpoint tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, lo que sugiere que no ha sido validado por la comunidad; la fecha de creacion es 2026-12-16, por lo que se trata de un artefacto muy reciente. El tamano del repo aparece como 0.0 GB en los metadatos, lo que puede indicar que los pesos no estan subidos o que el calculo de tamano no se ha actualizado.
- Dependencia de codigo externo: el ejemplo de carga importa `src.utils.runtime`, que no forma parte del paquete `transformers`; es necesario disponer del repositorio de codigo del autor.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_5m_selfies_atomwise_955ca157
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion proporcionada.

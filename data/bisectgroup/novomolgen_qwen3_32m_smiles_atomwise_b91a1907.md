# bisectgroup/NovoMolGen_qwen3_32m_smiles_atomwise_b91a1907

## Resumen

NovoMolGen_qwen3_32m_smiles_atomwise_b91a1907 es un modelo de lenguaje quimico preentrenado por bisectgroup, basado en la arquitectura Qwen3 y especializado en generacion de moleculas representadas como cadenas SMILES. Con 31.928.064 parametros (aproximadamente 32 millones) y una ventana de contexto no disponible en la informacion proporcionada, el modelo se distribuye en formato safetensors bajo licencia Apache 2.0 y se integra con la libreria transformers.

El modelo forma parte de la familia NovoMolGen, entrenada bajo parametrizacion de actualizacion maxima (muP) con anchura base d_base = 384. Este checkpoint concreto tiene d_model = 384, por lo que su multiplicador de lectura muP es 1 (logit_mult = 384 / 384). Es relevante porque ejemplifica una tendencia creciente: modelos pequenos y especializados en dominios cientificos concretos (quimica) que pueden ejecutarse en hardware modesto y servir como base para tareas de diseno molecular, filtrado de compuestos o generacion condicionada.

El modelo esta orientado a generacion de texto con la etiqueta atomwise y SMILES, lo que sugiere un entrenamiento a nivel de atomo sobre representaciones lineales de moleculas. Su tamano reducido lo hace especialmente adecuado para experimentacion rapida, fine-tuning en dominios quimicos y despliegue en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3 (transformer decoder-only) |
| Parametros totales | 31.928.064 (~32 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no especificada en la model card) |
| Idiomas soportados | no disponible (modelo especializado en SMILES, no en lenguaje natural) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Anchura base muP (d_base) | 384 |
| d_model del checkpoint | 384 |
| logit_mult muP | 1 (384 / 384) |
| Tamano del repositorio | 1.9 GB |

## Arquitectura y entrenamiento

El modelo utiliza la arquitectura Qwen3, un transformer decoder-only con mecanismos de atencion estandar, adaptada al dominio quimico. El entrenamiento se realiza bajo parametrizacion de actualizacion maxima (muP), una tecnica que permite transferir hiperparametros optimos entre anchuras de modelo y facilita el escalado. En concreto, todos los modelos NovoMolGen se entrenan con d_base = 384 y aplican un multiplicador de lectura sobre los logits: logits = raw_logits * (384.0 / d_model). Para este checkpoint, con d_model = 384, el multiplicador es exactamente 1.

La model card advierte de forma explicita que no se debe muestrear directamente con AutoModelForCausalLM o AutoModelForSeq2SeqLM sin aplicar el multiplicador de lectura muP, ya que en anchuras distintas de 384 la temperatura efectiva de los logits seria incorrecta. El cargador recomendado es load_novomolgen, que instala automaticamente el hook de escalado de lectura. No se proporcionan en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La etiqueta atomwise y smiles_atomwise indica que el modelo fue entrenado sobre representaciones SMILES tokenizadas a nivel de atomo, lo que es coherente con tareas de generacion molecular donde la validez sintactica de la cadena SMILES es critica. No se especifican innovaciones adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de cadenas SMILES correspondientes a moleculas quimicas.
- Modelado de lenguaje quimico a nivel de atomo (atomwise), orientado a la generacion de estructuras validas.
- Generacion de texto autoregresiva estandar propia de la arquitectura Qwen3.
- Compatible con text-generation-inference y endpoints_compatible segun las etiquetas del Hub.
- No se documenta soporte de tool calling, function calling ni agentes multi-paso en la informacion disponible.
- No se documenta soporte multilingue en lenguaje natural; el dominio es SMILES.
- No se documenta modo thinking, vision ni audio.
- No se documenta razonamiento matematico ni generacion de codigo como capacidades especificas.

## Casos de uso

- Generacion de moleculas candidatas en descubrimiento de farmacos: el modelo puede muestrear cadenas SMILES nuevas que sirvan como punto de partida para cribado virtual, aprovechando su entrenamiento atomwise para producir estructuras sintacticamente validas con mayor frecuencia.
- Filtrado y priorizacion de librerias quimicas: dado un conjunto de SMILES, el modelo puede puntuar la probabilidad de cada cadena y descartar compuestos improbables o mal formados antes de pasar a simulaciones costosas.
- Fine-tuning en dominios quimicos especificos: con solo 32 millones de parametros, es viable reentrenar el modelo sobre subconjuntos como inhibidores de quinasas, moleculas organicas volatiles o compuestos con propiedades ADMET concretas, ajustando el checkpoint base a una familia quimica.
- Diseno molecular condicionado: mediante tecnicas de prompting o fine-tuning supervisado, el modelo puede generar moleculas que cumplan restricciones parciales (por ejemplo, presencia de un grupo funcional o un esqueleto dado) expresadas como prefijos SMILES.
- Experimentacion academica en modelado de lenguaje quimico: su tamano reducido permite ejecutar y modificar el modelo en una unica GPU consumer, lo que lo hace adecuado para estudiar efectos de muP, tokenizacion atomwise o estrategias de decodificacion en entornos de investigacion con presupuesto limitado.
- Generacion de datos sinteticos para aumento de datasets quimicos: el modelo puede producir moleculas adicionales para preentrenar o aumentar modelos mayores de prediccion de propiedades, siempre que se valide la validez y diversidad de las cadenas generadas.
- Integracion en pipelines de quimioinformatica via TGI: al ser endpoints_compatible, puede desplegarse detras de una API compatible con text-generation-inference y consumirse desde herramientas de quimioinformatica (RDKit, pipelines de docking) para generar y evaluar compuestos de forma automatizada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 31,9 millones de parametros en fp32 (unos 128 MB de pesos) o fp16/bf16 (unos 64 MB), el modelo cabe holgadamente en cualquier GPU consumer. El tamano del repositorio (1.9 GB) sugiere que incluye otros artefactos ademas de los pesos, pero los pesos en si son muy ligeros.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre es suficiente; no se requiere A100, H100 ni RTX 4090. Una RTX 3060, RTX 4070 o incluso una GPU integrada con suficiente memoria pueden ejecutarlo.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna, y tambien en CPU para inferencia de baja latencia.
- Opciones de despliegue: transformers con load_novomolgen (cargador recomendado por el autor), text-generation-inference (segun etiquetas del Hub), endpoints_compatible. No se documenta soporte explicito de llama.cpp, Ollama o vLLM en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Dado el tamano, se espera una latencia muy baja en GPU consumer, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NovoMolGen_qwen3_32m_smiles_atomwise_b91a1907 | ~32 M | no disponible | SMILES / quimica | Apache 2.0 | Hugging Face (bisectgroup) |
| Modelos quimicos comparables | no disponible | no disponible | quimica | no disponible | no disponible |
| Qwen3 base de 32M | no disponible | no disponible | lenguaje general | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos suficientes para comparar este checkpoint con alternativas concretas de la misma categoria (modelos de generacion molecular basados en lenguaje, como variantes de ChemGPT, MolGPT o modelos SMILES de tamanos similares). Se indica "no disponible" en lugar de inventar cifras.

## Limitaciones y advertencias

- Riesgo de generar cadenas SMILES sintacticamente invalidas o quimicamente improbables; se recomienda validar con RDKit u otra herramienta de quimioinformatica antes de usar las moleculas en pipelines reales.
- La model card advierte de forma critica de no muestrear con AutoModelForCausalLM o AutoModelForSeq2SeqLM sin aplicar el multiplicador muP; hacerlo en anchuras distintas de 384 produce una temperatura efectiva incorrecta. En este checkpoint concreto (d_model = 384) el multiplicador es 1, pero el uso correcto sigue siendo load_novomolgen.
- No se documenta la longitud de contexto, por lo que no se puede garantizar la generacion de moleculas muy grandes o la condicionacion con prompts largos.
- No se documentan sesgos conocidos ni evaluaciones de seguridad en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero no se documentan terminos adicionales ni restricciones especificas del autor.
- El modelo no es un modelo de proposito general: no debe usarse para generacion de texto en lenguaje natural, codigo, matematicas ni tareas fuera del dominio quimico.
- El numero de descargas (3) y likes (0) indica un modelo muy reciente y poco validado por la comunidad; conviene tratarlo como experimental.
- No se documenta soporte de tool calling, agentes ni modo thinking, por lo que no es adecuado para flujos agenticos complejos.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_32m_smiles_atomwise_b91a1907
- No se han encontrado en la informacion proporcionada otros enlaces a papers, blogs, repositorios o demos.

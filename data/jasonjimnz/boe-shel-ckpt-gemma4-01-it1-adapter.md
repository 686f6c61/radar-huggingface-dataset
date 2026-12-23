# jasonjimnz/BOE-SHEL-ckpt-gemma4-01-it1-adapter

## Resumen

BOE-SHEL-ckpt-gemma4-01-it1-adapter es un adaptador LoRA publicado por el usuario jasonjimnz sobre el modelo base google/gemma-4-26B-A4B-it. Se trata de un checkpoint intermedio generado automaticamente por un bucle de entrenamiento denominado BOE-SHEL (CICLO 2, tematica 01), destinado a evaluaciones internas del propio loop mediante un endpoint dedicado con el adaptador cargado.

El adaptador emplea PEFT con rango 8 y alpha 8, y aplica las matrices LoRA unicamente sobre las proyecciones q_proj y v_proj de un subconjunto de capas de atencion del modelo base (capas 0, 1, 10, 11 y 12). No se proporciona informacion sobre el dataset de entrenamiento, el numero de pasos ni los resultados de evaluacion, y el repositorio aparece vacio (0.0 GB) en el momento de la consulta.

Su relevancia es limitada fuera del contexto del proyecto que lo genera: no es un modelo autonomo, sino un artefacto de investigacion sin evals registrados y sin documentacion sobre el dominio objetivo, por lo que debe tratarse como un experimento en curso y no como un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE (modelo base google/gemma-4-26B-A4B-it) |
| Parametros totales | No disponible (adaptador LoRA; el modelo base tiene 26B) |
| Parametros activos | No disponible (modelo base con 4B activos segun su denominacion A4B) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Rango LoRA (r) | 8 |
| Alpha LoRA | 8 |
| Modulos objetivo | q_proj y v_proj en capas 0, 1, 10, 11 y 12 de self_attn |
| Modelo base | google/gemma-4-26B-A4B-it |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de bajo rango (r=8, alpha=8) que se inyecta en el modelo base google/gemma-4-26B-A4B-it, un transformer Mixture-of-Experts con 26.000 millones de parametros totales y aproximadamente 4.000 millones activos por token, segun la nomenclatura del propio identificador. Las matrices LoRA se aplican exclusivamente a las proyecciones de query y value de la atencion en cinco capas concretas (0, 1, 10, 11 y 12), lo que supone una intervencion muy acotada sobre el modelo original.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de tecnicas de alineacion como RLHF o DPO, ni sobre hiperparametros adicionales (learning rate, batch size, epocas). La model card indica que el adaptador fue publicado automaticamente por el runner de evaluacion del loop BOE-SHEL (evals/runner.py) el 23 de diciembre de 2026, y que su proposito declarado es servir de checkpoint desplegado en GPUs dedicadas para las evaluaciones del propio bucle. No se documenta ninguna innovacion tecnica adicional.

## Capacidades

- Generacion de texto heredada del modelo base google/gemma-4-26B-A4B-it, condicionada por el ajuste LoRA.
- Razonamiento y codigo: capacidades potenciales del modelo base, no verificadas para este adaptador.
- Tool calling y function calling: no documentado para este adaptador.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no documentadas (el campo de idiomas aparece como no disponible).
- Capacidades especiales (modo thinking, vision, audio): no documentadas.
- No se han registrado evaluaciones que confirmen ninguna capacidad especifica del adaptador.

## Casos de uso

- Evaluacion interna del loop BOE-SHEL: el caso de uso declarado en la model card es servir como checkpoint desplegado en un endpoint dedicado con el adaptador cargado para ejecutar las evaluaciones del propio bucle de entrenamiento.
- Experimentacion academica con LoRA de bajo rango: util para reproducir el efecto de adaptar solo q_proj y v_proj en capas concretas de un MoE de 26B, comparando frente a adaptadores con mayor cobertura de modulos.
- Pruebas de infraestructura PEFT: sirve como caso de prueba para validar pipelines de carga de adaptadores con PeftModel.from_pretrained sobre modelos base Gemma.
- Investigacion sobre ajuste selectivo de capas: permite estudiar si modificar unicamente las capas 0, 1, 10, 11 y 12 produce cambios medibles en el comportamiento del modelo base.
- Reproduccion de experimentos del proyecto BOE-SHEL: al estar versionado como ckpt-01-it1, puede emplearse para trazar la evolucion de iteraciones del ciclo 2, tematica 01.
- Docencia sobre PEFT: ejemplo minimo de configuracion LoRA (r=8, alpha=8) sobre un modelo grande para ilustrar el flujo completo de carga y uso con transformers y peft.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente "(sin eval registrado todavia)" en la seccion de evaluaciones.

## Requisitos de hardware

- VRAM para inferencia: depende del modelo base google/gemma-4-26B-A4B-it. Con 26B parametros totales, en precision bf16 se estiman aproximadamente 52 GB de VRAM, mas el overhead de activaciones y KV cache; no se proporcionan cifras oficiales en la informacion disponible.
- Con cuantizacion de 8 bits se estimarian en torno a 26-28 GB y en 4 bits alrededor de 14-16 GB, aunque estos valores son estimaciones generales y no estan confirmados para este modelo.
- GPU recomendadas: por el tamano del modelo base, se requeririan GPUs de centro de datos como A100 80GB, H100 o L40S para bf16; no hay recomendaciones oficiales publicadas.
- GPU de consumo: en cuantizacion 4 bits podria caber en GPUs de 24 GB como RTX 4090 o RTX 3090, sujeto a verificacion practica.
- Opciones de despliegue: al ser un adaptador PEFT, debe cargarse junto al modelo base mediante PeftModel.from_pretrained; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, aunque el formato LoRA es compatible con algunos de estos servidores.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| BOE-SHEL-ckpt-gemma4-01-it1-adapter | LoRA r=8 sobre base 26B (4B activos) | No disponible | MIT | Hugging Face, 0 descargas | Sin evals registrados; checkpoint intermedio |
| google/gemma-4-26B-A4B-it | 26B totales / 4B activos | No disponible | No disponible en la informacion | Hugging Face | Modelo base sin adaptar; capacidades completas |
| Adaptadores LoRA tipicos sobre modelos Gemma | Depende de r y modulos | No disponible | Variable | Hugging Face | Sin datos concretos comparables en la informacion proporcionada |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas concretas; la informacion disponible solo identifica el modelo base y las caracteristicas del adaptador.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al heredarse del modelo base, podria presentar los sesgos de este, pero no hay informacion especifica.
- Riesgo de alucinacion: no evaluado; no existen resultados de evaluacion que permitan estimarlo.
- Limitaciones de contexto o idioma: no disponibles; el campo de idiomas figura como no disponible.
- Restricciones de licencia: el adaptador se publica bajo licencia MIT, pero el uso comercial depende tambien de la licencia del modelo base google/gemma-4-26B-A4B-it, que no se detalla en la informacion proporcionada.
- El repositorio aparece con tamano 0.0 GB, lo que sugiere que los pesos del adaptador podrian no estar subidos o ser de tamano minimo; conviene verificar antes de su uso.
- Se trata de un checkpoint intermedio (ckpt-01-it1) publicado automaticamente por un bucle de entrenamiento, sin evaluaciones registradas; no es un modelo final ni validado para produccion.
- La model card no documenta el dataset ni el objetivo de la tematica 01 del ciclo 2, por lo que se desconoce el dominio para el que fue ajustado.
- No hay informacion sobre el soporte de tool calling, agentes o capacidades multilingues en este adaptador concreto.

## Enlaces

- Hugging Face: https://huggingface.co/jasonjimnz/BOE-SHEL-ckpt-gemma4-01-it1-adapter
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Libreria PEFT: https://huggingface.co/docs/peft
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la informacion disponible.

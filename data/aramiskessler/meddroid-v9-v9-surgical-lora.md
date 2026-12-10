# aramiskessler/meddroid-v9-v9-surgical-lora

## Resumen

meddroid-v9-v9-surgical-lora es un adaptador LoRA (PEFT) publicado por el usuario aramiskessler sobre el modelo base unsloth/medgemma-4b-it-unsloth-bnb-4bit, una version cuantizada en 4 bits del modelo MedGemma 4B de Google orientado al dominio medico. El adaptador se ha entrenado combinando SFT (supervised fine-tuning) y GRPO (Group Relative Policy Optimization), segun las etiquetas de la model card, lo que sugiere un pipeline de ajuste supervisado seguido de optimizacion por refuerzo.

El nombre del repositorio indica un enfoque en el dominio quirurgico ("surgical"), aunque la model card no documenta ni el dataset de entrenamiento, ni los hiperparametros, ni los objetivos concretos del ajuste. El repositorio ocupa 0,1 GB, lo que es coherente con un adaptador LoRA sobre un modelo de 4B de parametros y no con un modelo completo.

La relevancia de esta ficha es limitada por la escasez de documentacion: la model card es una plantilla sin rellenar, con la mayoria de campos marcados como "More Information Needed". Se trata de un artefacto experimental sin descargas ni interacciones en el momento de la consulta, y no debe considerarse listo para produccion sin una evaluacion independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer MedGemma 4B (modelo base multimodal de Google, no confirmado en la model card) |
| Parametros totales | No disponible para el adaptador; modelo base de 4B (segun identificador del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Modelo base en 4 bits (bnb-4bit segun identificador); el adaptador se distribuye en safetensors |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre unsloth/medgemma-4b-it-unsloth-bnb-4bit, una version del modelo MedGemma 4B de Google preparada con Unsloth y cuantizada en 4 bits mediante bitsandbytes. MedGemma es un modelo de la familia Gemma orientado a tareas medicas, con capacidades multimodales (texto e imagen medica) segun la documentacion publica de Google, aunque la model card del adaptador no confirma que se hayan preservado dichas capacidades tras el ajuste.

El entrenamiento combina SFT y GRPO, segun las etiquetas del repositorio. GRPO es una variante de optimizacion por politica proximal que estima la linea base a partir de un grupo de respuestas muestreadas, lo que permite entrenar con recompensas sin un modelo critico separado. No se documentan el numero de tokens de entrenamiento, la composicion del dataset, las recompensas utilizadas en GRPO, los hiperparametros ni el regimen de precision. La version de PEFT indicada es 0.22.0.

## Capacidades

- Generacion de texto conversacional en el dominio medico, heredada del modelo base MedGemma.
- Ajuste orientado a tareas quirurgicas segun el identificador del repositorio, sin documentacion que lo confirme.
- Posible capacidad multimodal (texto e imagen) heredada de MedGemma, no verificada tras el ajuste.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.
- Modo de razonamiento explicito (etiquetas think): no disponible.

## Casos de uso

- Prototipado de asistentes clinicos especializados en cirugia: el adaptador puede emplearse para experimentar con respuestas a preguntas sobre procedimientos quirurgicos, siempre con supervision de personal clinico y sin uso autonomo.
- Investigacion sobre ajuste fino con GRPO en dominios medicos: sirve como referencia reproducible para estudiar como afecta el refuerzo por recompensas a un modelo medico de 4B.
- Generacion de resumenes de notas operatorias: el modelo base MedGemma esta orientado a texto clinico, y el ajuste podria especializar el estilo, aunque no hay evaluacion publicada.
- Educacion medica y simulacion de casos: util para generar escenarios quirurgicos de practica en entornos controlados, con revision humana obligatoria.
- Base para comparativas de adaptadores LoRA en el dominio sanitario: al ser un artefacto pequeno y ligero, facilita experimentos de ablation frente a otros adaptadores.
- Integracion en pipelines de investigacion con Unsloth y TRL: el stack declarado (unsloth, trl, peft) permite reproducir el entrenamiento y extenderlo con nuevos datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador en si ocupa unos 0,1 GB; el modelo base en 4 bits requiere aproximadamente 3-4 GB de VRAM para pesos, mas memoria para el contexto y el runtime.
- GPU recomendadas: RTX 3090, RTX 4090, A100 o H100 para despliegues con contexto largo o lotes grandes.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas de VRAM en configuracion 4 bits, aunque el contexto efectivo dependera de la memoria disponible.
- Opciones de despliegue: transformers con PEFT, vLLM con soporte de adaptadores LoRA, TGI y llama.cpp si se convierte el modelo fusionado a GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| meddroid-v9-v9-surgical-lora | Adaptador sobre 4B | No disponible | No disponible | Hugging Face (0 descargas) |
| MedGemma 4B (modelo base) | 4B | No disponible en esta ficha | Gemma terms (segun Google) | Hugging Face |
| Modelos medicos abiertos de 7B-8B | 7B-8B | Variable | Variable | Hugging Face |

No se dispone de datos de rendimiento comparativo para este adaptador.

## Limitaciones y advertencias

- La model card es una plantilla sin rellenar: no hay informacion sobre datos, evaluacion, sesgos ni uso previsto.
- Riesgo elevado de alucinacion en contenido clinico, agravado por la falta de evaluacion publicada.
- No apto para uso clinico real sin validacion externa y supervision medica.
- Licencia no especificada: no se puede confirmar el uso comercial ni la redistribucion.
- El ajuste sobre un modelo cuantizado en 4 bits puede degradar la calidad respecto al modelo original en precision completa.
- Sin descargas ni interacciones: no hay evidencia de uso en la comunidad.
- Idiomas soportados no documentados; el comportamiento multilingue es incierto.

## Enlaces

- Hugging Face: https://huggingface.co/aramiskessler/meddroid-v9-v9-surgical-lora
- Modelo base: https://huggingface.co/unsloth/medgemma-4b-it-unsloth-bnb-4bit
- Paper de referencia sobre impacto ambiental citado en la model card: https://arxiv.org/abs/1910.09700
- Calculadora de impacto ML: https://mlco2.github.io/impact#compute

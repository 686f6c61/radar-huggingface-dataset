# freakzy-spec/Legal-Qwen-SFT-Indo

## Resumen

Legal-Qwen-SFT-Indo es un ajuste fino (SFT) del modelo Qwen2.5-3B-Instruct, desarrollado por el usuario freakzy-spec y publicado en Hugging Face bajo licencia Apache 2.0. El modelo parte del checkpoint cuantizado en 4 bits de Unsloth (unsloth/Qwen2.5-3B-Instruct-bnb-4bit) y se ha entrenado con la libreria Unsloth junto con TRL de Hugging Face, lo que segun el autor permitio un entrenamiento dos veces mas rapido. Con 3.085.938.688 parametros (aproximadamente 3,09 mil millones) y una arquitectura transformer de tipo Qwen2, se posiciona en la gama de modelos pequenos orientados a generacion de texto conversacional.

Por el nombre del repositorio ("Legal" e "Indo"), el ajuste parece orientado a dominio juridico e indonesio, aunque la model card no documenta el dataset de entrenamiento, el idioma de los datos ni los objetivos concretos del fine-tuning. El unico idioma declarado oficialmente en las etiquetas es el ingles, lo que contrasta con la posible orientacion indonesia sugerida por el nombre. Esta falta de documentacion es una limitacion importante a la hora de evaluar el modelo.

El modelo es relevante principalmente como ejemplo de flujo de trabajo de ajuste fino ligero con Unsloth sobre un modelo base pequeno y abierto, y como posible punto de partida para tareas de generacion de texto en dominio juridico. No obstante, su escasa documentacion, el bajo numero de descargas (32) y la ausencia de benchmarks publicados lo convierten en un artefacto experimental mas que en un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 3.085.938.688 (aprox. 3,09 B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible (heredada del base Qwen2.5-3B-Instruct, no confirmada en la model card) |
| Tipos de cuantizacion | el checkpoint base es bnb-4bit; el modelo publicado esta en safetensors (precision no detallada) |
| Idiomas soportados | en (ingles), segun la model card |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino supervisado (SFT) de Qwen2.5-3B-Instruct, un transformer decoder-only denso de aproximadamente 3,09 mil millones de parametros. El entrenamiento se realizo partiendo del checkpoint cuantizado en 4 bits de Unsloth (unsloth/Qwen2.5-3B-Instruct-bnb-4bit) y se llevo a cabo con la libreria Unsloth combinada con TRL de Hugging Face, una combinacion habitual para fine-tuning eficiente en memoria. La model card indica que el entrenamiento fue "2x faster" gracias a Unsloth, pero no aporta detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, la presencia de RLHF/DPO ni hiperparametros.

No se documenta ninguna innovacion tecnica adicional mas alla del uso de Unsloth para acelerar el entrenamiento. No hay informacion sobre la longitud de contexto efectiva tras el ajuste, sobre si se aplicaron tecnicas como LoRA/QLoRA (aunque el uso de un base bnb-4bit sugiere cuantizacion en el entrenamiento) ni sobre el proceso de mezcla de datos. Tampoco se especifica si el ajuste fue completo o mediante adaptadores, ni si se realizo merge de pesos.

## Capacidades

- Generacion de texto conversacional en ingles, heredada del modelo base Qwen2.5-3B-Instruct.
- Razonamiento basico y respuesta a instrucciones, con posible especializacion en dominio juridico segun el nombre del repositorio (no documentado).
- Soporte de tool calling / function calling: no confirmado en la model card; el base Qwen2.5-Instruct lo soporta, pero no hay evidencia de que el ajuste lo preserve.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: la model card solo declara ingles; el posible soporte de indonesio no esta confirmado.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Prototipado de asistentes juridicos en ingles: el modelo puede generar borradores de respuestas y resumenes de documentos legales, aunque la falta de documentacion sobre el dataset obliga a validar su comportamiento antes de usarlo en produccion.
- Experimentacion con fine-tuning ligero: sirve como ejemplo reproducible de un pipeline Unsloth + TRL sobre un modelo de 3 B, util para equipos que quieran replicar el flujo con sus propios datos.
- Clasificacion y extraccion de entidades en textos legales: con prompts adecuados puede etiquetar clausulas o extraer partes de un contrato, siempre con supervision humana.
- Generacion de respuestas en entornos de bajo recursos: con 3,09 B de parametros y cuantizacion 4 bits, puede desplegarse en GPUs de consumo para tareas de generacion de texto sin requisitos elevados.
- Base para ajustes posteriores en otros dominios: al ser un checkpoint SFT abierto con licencia Apache 2.0, puede reutilizarse como punto de partida para nuevos fine-tunings.
- Educacion y demostraciones: util para mostrar en talleres como un modelo pequeno puede especializarse en un dominio concreto con recursos limitados.
- Investigacion sobre sesgos en modelos juridicos: permite analizar como un SFT sobre Qwen2.5-3B afecta al comportamiento en consultas legales, comparandolo con el base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 3,09 B de parametros. En FP16 requiere aproximadamente 6,2 GB de pesos; en 8 bits, unos 3,1 GB; en 4 bits, unos 1,6 GB, mas el overhead de activaciones y cache KV.
- GPU recomendadas: para FP16, una RTX 3060 de 12 GB o superior; para cuantizacion 4 bits, una RTX 3050 de 8 GB o incluso GPUs con 6 GB pueden ser suficientes. En servidor, A100 o H100 no son necesarias por tamano, pero permiten mayor throughput.
- Cabe en GPU de consumo: si, en la mayoria de GPUs consumer modernas con al menos 8 GB de VRAM usando cuantizacion.
- Opciones de despliegue: transformers, text-generation-inference (TGI), vLLM, llama.cpp (previa conversion a GGUF), Ollama (previa conversion) y endpoints compatibles.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Legal-Qwen-SFT-Indo | 3,09 B | no disponible | Apache 2.0 | Hugging Face (32 descargas) | SFT de Qwen2.5-3B-Instruct, documentacion escasa |
| Qwen2.5-3B-Instruct | 3,09 B | 32.768 tokens (segun documentacion oficial de Qwen, no confirmado en esta ficha) | Apache 2.0 | Hugging Face, ampliamente usado | Modelo base, con benchmarks publicados por el autor |
| Llama 3.2-3B-Instruct | 3,21 B | 128.000 tokens (segun documentacion oficial de Meta) | Llama 3.2 Community License | Hugging Face | Alternativa de tamano similar, licencia mas restrictiva |
| Phi-3.5-mini-instruct | 3,8 B | 128.000 tokens (segun documentacion oficial de Microsoft) | MIT | Hugging Face | Modelo pequeno con buen rendimiento en razonamiento |

## Limitaciones y advertencias

- Documentacion muy escasa: no se detalla el dataset de entrenamiento, el numero de tokens, los hiperparametros ni el proceso de evaluacion, lo que impide conocer su calidad real.
- Posible desalineacion entre el nombre ("Legal", "Indo") y el idioma declarado (solo ingles): no hay confirmacion de que el modelo funcione bien en indonesio ni en dominio juridico.
- Riesgo de alucinacion: como todo modelo de 3 B ajustado con SFT, puede generar contenido legal incorrecto o inventado; no debe usarse sin supervision en contextos juridicos.
- Sesgos conocidos: no documentados; al heredar el base Qwen2.5, puede arrastrar sesgos del corpus original.
- Limitaciones de contexto e idioma: la longitud de contexto efectiva no esta confirmada; el soporte multilingue no esta verificado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen2.5 tambien es Apache 2.0, por lo que no hay restricciones adicionales conocidas; aun asi, conviene revisar la licencia del checkpoint de Unsloth.
- Caveat para produccion: con 32 descargas y sin benchmarks, no es recomendable desplegarlo en produccion sin una evaluacion interna exhaustiva.
- El checkpoint base esta cuantizado en 4 bits (bnb-4bit); si el modelo publicado conserva esa cuantizacion, la calidad puede ser inferior a la de un modelo en FP16.

## Enlaces

- Hugging Face: https://huggingface.co/freakzy-spec/Legal-Qwen-SFT-Indo
- Modelo base en Hugging Face: https://huggingface.co/unsloth/Qwen2.5-3B-Instruct-bnb-4bit
- Repositorio de Unsloth: https://github.com/unslothai/unsloth
- Libreria TRL de Hugging Face: https://github.com/huggingface/trl

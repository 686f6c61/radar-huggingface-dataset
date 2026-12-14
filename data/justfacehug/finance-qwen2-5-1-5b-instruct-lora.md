# justfacehug/finance-qwen2.5-1.5b-instruct-lora

## Resumen

Finance Qwen2.5-1.5B-Instruct LoRA es un adaptador PEFT (LoRA) desarrollado por el usuario justfacehug que ajusta el modelo base Qwen2.5-1.5B-Instruct para responder preguntas de tematica financiera. No se trata de un modelo completo, sino de un conjunto de pesos de bajo rango que se cargan sobre el modelo base original mediante la libreria PEFT. El objetivo declarado es servir como experimento educativo para explicar conceptos financieros como la diferencia entre ingresos y beneficios.

El adaptador cubre las proyecciones query, key, value, output, gate, up y down en las 28 capas del transformer base, con rango 8, alpha 16 y dropout de 0,05. En total contiene 392 tensores LoRA que suman 9.232.384 parametros. El repositorio incluye el tokenizer y la plantilla de chat guardados junto al adaptador.

La relevancia de esta ficha es limitada: el modelo no publica datos de entrenamiento, evaluacion ni licencia propia, y el propio autor lo restringe a experimentos educativos. Resulta util como ejemplo de fine-tuning LoRA sobre un modelo pequeno de 1.500 millones de parametros, pero no como solucion lista para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen2.5-1.5B-Instruct |
| Parametros totales | 9.232.384 en el adaptador (392 tensores LoRA); el modelo base Qwen2.5-1.5B-Instruct tiene 1.500 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base, no especificada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | no disponible (se incluye LICENSE-Qwen del modelo base) |
| Formato de pesos | safetensors (checkpoint PEFT) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 8 con alpha 16 y dropout 0,05 aplicado sobre el modelo Qwen2.5-1.5B-Instruct, un transformer decoder-only de 1.500 millones de parametros. Las matrices LoRA se insertan en las proyecciones query, key, value, output, gate, up y down de las 28 capas del modelo base, generando 392 tensores y 9.232.384 parametros entrenables.

No se documenta en la model card el dataset de entrenamiento, el numero de tokens utilizados, la composicion de los datos ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se describe el procedimiento de evaluacion. El autor indica explicitamente que no se realiza ninguna afirmacion de precision al respecto.

## Capacidades

- Generacion de texto conversacional en el dominio financiero (explicacion de conceptos como ingresos frente a beneficios).
- Razonamiento basico y respuesta a preguntas de tematica economica y financiera.
- Soporte de plantilla de chat (chat template) incluida en el repositorio, compatible con el formato de mensajes de Qwen.
- Capacidades heredadas del modelo base Qwen2.5-1.5B-Instruct, no verificadas ni documentadas para este adaptador.
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Prototipado educativo de asistentes financieros: permite experimentar con un modelo pequeno ajustado a terminologia financiera sin necesidad de GPUs de gran capacidad, cargando el adaptador sobre el modelo base en entornos de desarrollo.
- Demostraciones de fine-tuning LoRA: sirve como ejemplo reproducible de como aplicar PEFT sobre Qwen2.5-1.5B-Instruct para una tarea de dominio, util en cursos y tutoriales.
- Generacion de explicaciones conceptuales: el modelo puede redactar definiciones de terminos financieros basicos (ingresos, beneficios, margenes) para materiales de formacion, siempre con revision humana.
- Base para experimentos de adaptacion de dominio: investigadores pueden partir de este adaptador para comparar estrategias de fine-tuning en el ambito financiero.
- Integracion en notebooks de investigacion: al ser un checkpoint PEFT ligero (repositorio de 0,0 GB), se integra facilmente en entornos como Google Colab o Jupyter para pruebas rapidas.
- Evaluacion comparativa de adaptadores: permite medir el efecto de un LoRA de rango 8 sobre un modelo de 1.500 millones de parametros frente al modelo base sin ajustar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor declara que el dataset de entrenamiento y el procedimiento de evaluacion no estan documentados y que no se realiza ninguna afirmacion de precision.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; el modelo base de 1.500 millones de parametros en precision FP16 requiere aproximadamente 3 GB de VRAM, mas el adaptador (unos 37 MB en FP32). En cuantizacion de 4 bits, el modelo base puede ocupar alrededor de 1 GB, aunque no se documentan cuantizaciones para este adaptador.
- GPU recomendadas: no especificadas; por tamano, el modelo base cabe en GPUs consumer como RTX 3060, RTX 4060, RTX 4090, asi como en A100 y H100.
- Cabe en GPU consumer: si, en la mayoria de GPUs consumer con al menos 4-6 GB de VRAM para el modelo base en FP16.
- Opciones de despliegue: PEFT + Transformers (metodo documentado en la model card), con posibilidad de fusionar el adaptador en el modelo base para usar vLLM, llama.cpp u Ollama, aunque esto no se documenta en el repositorio.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Finance Qwen2.5-1.5B-Instruct LoRA | 9,23 M en adaptador (base 1,5 B) | no disponible | no disponible | Hugging Face (0 descargas) |
| Qwen2.5-1.5B-Instruct (base) | 1,5 B | no disponible en esta ficha | Qwen license | Hugging Face, ampliamente usado |
| Otros adaptadores LoRA financieros de Qwen | no disponible | no disponible | variable | Hugging Face |

No se dispone de datos de rendimiento comparativo con alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El autor advierte que el modelo puede producir cifras o explicaciones incorrectas; las afirmaciones financieras deben verificarse contra fuentes originales.
- Los pesos no contienen datos de mercado en vivo.
- El dataset de entrenamiento y el procedimiento de evaluacion no estan documentados, por lo que no existe ninguna garantia de precision.
- Uso declarado exclusivamente para experimentos educativos; no se recomienda para produccion.
- Licencia no disponible: el repositorio incluye la licencia del modelo base (LICENSE-Qwen), pero no se especifica una licencia propia para el adaptador, lo que genera incertidumbre sobre el uso comercial.
- Las aplicaciones web con Transformers.js y ONNX requieren una exportacion separada del modelo base con el adaptador fusionado; este repositorio solo contiene el checkpoint PEFT.
- Riesgo de sesgos y alucinaciones inherente al modelo base y al ajuste, no evaluado por el autor.
- Limitaciones de contexto e idioma no documentadas.

## Enlaces

- Hugging Face: https://huggingface.co/justfacehug/finance-qwen2.5-1.5b-instruct-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Licencia del modelo base incluida en el repositorio: LICENSE-Qwen (ruta relativa en el repo)

# AhoosAI/nimbus-1-1-prime-ee

## Resumen

Nimbus 1.1 Prime-EE es un adaptador QLoRA publicado por AhoosAI sobre el modelo base Qwen/Qwen2.5-Coder-7B-Instruct. No es un modelo completo, sino un conjunto de pesos LoRA (40.370.176 parametros entrenables, un 0,53% del total) que se carga junto al modelo base para modificar su comportamiento en tareas concretas de desarrollo web. El objetivo declarado no es mejorar la capacidad de programacion bruta, sino corregir malos habitos del modelo base: atributos `dir="ltr"` fijados a mano, uso de `margin-left` en lugar de propiedades logicas, controles de formulario sin `<label>`, Dockerfiles que se ejecutan como root.

El adaptador se centra en tres areas: CSS logico y soporte RTL, accesibilidad y endurecimiento de contenedores. Ademas, el autor declara un interes especial por el persa (farsi) como idioma de respuesta, manteniendo la coherencia linguistica en paginas de derecha a izquierda sin recaer en el ingles a mitad de respuesta. Los idiomas declarados son ingles, persa, arabe, espanol y portugues.

Es relevante ahora porque ejemplifica una tendencia practica: adaptadores pequenos y baratos de entrenar que especializan modelos de codigo de 7B en convenciones de calidad concretas, en lugar de perseguir mejoras generales en benchmarks. La licencia Apache 2.0 y el formato PEFT lo hacen facil de integrar en pipelines existentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (QLoRA) sobre transformer decoder-only denso (Qwen2.5-Coder-7B-Instruct) |
| Parametros totales | 7.655.986.688 (modelo base); 40.370.176 entrenables en el adaptador (0,53%) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | Base entrenado en 4-bit nf4 con doble cuantizacion; el adaptador se distribuye en safetensors (precision del adaptador no especificada) |
| Idiomas soportados | en, fa, ar, es, pt |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA); no se distribuyen pesos del modelo base |

## Arquitectura y entrenamiento

El adaptador se entrena con QLoRA sobre Qwen2.5-Coder-7B-Instruct cuantizado a 4-bit nf4 con doble cuantizacion. La configuracion LoRA usa r=16, alpha=32, dropout de 0,05 y aplica a los modulos q, k, v, o, gate, up y down. El entrenamiento consistio en una sola epoca (210 pasos, batch efectivo de 16, secuencia de 2048 tokens) con learning rate 2e-4 y scheduler coseno. El dataset tiene 3.462 filas: 2.262 de comportamiento y 1.200 de codigo publico minado.

La innovacion metodologica esta en el enfoque de evaluacion tanto como en el entrenamiento: el autor construyo una suite propia de 105 tareas con reglas verificables por maquina y ejecuto las mismas tareas con el adaptador activado y desactivado, en las mismas condiciones. Esto permite atribuir las diferencias al adaptador en lugar de a variaciones del harness. El entrenamiento se disena explicitamente sobre comportamiento (convenciones, accesibilidad, seguridad de contenedores) y no sobre codigo que el modelo base ya habia visto, para evitar sobreajuste a distribuciones de entrenamiento conocidas.

## Capacidades

- Generacion de codigo en el contexto de conversacion, heredada del modelo base Qwen2.5-Coder-7B-Instruct.
- Generacion de frontend con CSS logico: propiedades como `margin-inline-start`, `inset` logico y direccion RTL correcta sin correccion posterior.
- Accesibilidad en formularios y componentes: etiquetas `<label>` asociadas, atributos `alt` en imagenes, manejo de escape en dialogos.
- Endurecimiento de Dockerfiles: ejecucion como usuario no root y practicas de contenedor mas seguras.
- Respuesta multilingue en ingles, persa, arabe, espanol y portugues, manteniendo el idioma de la consulta.
- Soporte especifico de contenido de derecha a izquierda (RTL) para paginas en persa y arabe.
- Capacidad de tool calling y function calling: no documentada en la informacion disponible (el modelo base la soporta, pero el adaptador no la menciona).
- Modo thinking o razonamiento extendido: no disponible en la informacion proporcionada.

## Casos de uso

- Generacion de interfaces RTL para mercados de Oriente Medio: el adaptador produce marcado con direccion correcta y propiedades logicas, evitando el trabajo de correccion posterior que requiere el modelo base en paginas en persa o arabe.
- Auditoria de accesibilidad en componentes de formulario: se puede usar para generar o revisar formularios garantizando `<label>` asociados y atributos `alt`, reduciendo el riesgo de incumplimiento de WCAG.
- Migracion de CSS fisico a CSS logico: util para refactorizar hojas de estilo que usan `margin-left`/`padding-right` hacia propiedades `inline-start`/`inline-end`, con el adaptador generando las transformaciones.
- Endurecimiento de pipelines de contenedores: genera Dockerfiles con usuario no root y practicas de seguridad, adecuado para equipos que revisan configuraciones de despliegue.
- Asistente de codigo multilingue para equipos distribuidos: responde en el idioma de la consulta (incluido espanol y portugues) sin cambiar a ingles a mitad de respuesta, lo que facilita su integracion en equipos hispanohablantes y lusofonos.
- Generacion de componentes de interfaz con convenciones de calidad: al integrarse en un pipeline de CI/CD, puede producir snippets de frontend que pasan comprobaciones automaticas de accesibilidad y direccionalidad.
- Soporte a desarrolladores en entornos de documentacion tecnica: la coherencia linguistica en persa y arabe lo hace util para generar documentacion o comentarios de codigo en esos idiomas.

## Benchmarks y rendimiento

Resultados publicados por el autor con `lm-evaluation-harness`:

| Benchmark | Puntuacion | Condiciones |
|---|---:|---|
| IFEval | 52,3 | prompt-level, strict |
| HumanEval | 61,6 | pass@1, greedy |
| MBPP | 67,2 | pass@1, 3-shot |

El autor advierte que estas cifras no se midieron en las mismas condiciones que las de otros modelos y que la comparacion con la tabla publica del modelo base (88,4 en HumanEval) no es directa: la evaluacion propia pide continuar una funcion a medio escribir, mientras que la publicada evalua en formato conversacional. La reproducibilidad de IFEval se verifico en dos maquinas con dias de diferencia (0,5231 y 0,6163).

Comparacion interna de la suite propia de 105 tareas, con el adaptador activado y desactivado en las mismas condiciones:

| Area | Antes | Despues | Diferencia |
|---|---:|---:|---:|
| Frontend | 9/20 | 15/20 | +6 |
| Backend | 14/20 | 15/20 | +1 |
| Debugging | 19/20 | 19/20 | 0 |
| Idioma | 24/25 | 24/25 | 0 |
| Especificaciones de imagen | 18/20 | 15/20 | −3 |
| Total | 84/105 | 88/105 | +3,8% |

Tareas que pasaron de fallo a exito: `fe-rtl-logical-properties`, `fe-rtl-direction`, `fe-logical-inset`, `fe-accessibility`, `fe-image-alt`, `fe-form-label`, `fe-dialog-escape`, `be-docker-hardening`, `be-docker-nonroot`, `lang-spanish-docker`.

## Requisitos de hardware

- VRAM estimada para inferencia: al ser un adaptador sobre un modelo de 7B, los requisitos son los del modelo base. En 4-bit (nf4) el modelo completo ocupa aproximadamente 4,5-5 GB; en 8-bit, unos 8 GB; en fp16, unos 15-16 GB. El adaptador anade unos 160 MB.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para cuantizacion 4-bit (RTX 3060 Ti, RTX 4060 Ti, RTX 4070); 16 GB o mas (RTX 4080, RTX 4090, A100) para fp16 o contextos largos.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB o mas con cuantizacion 4-bit.
- Opciones de despliegue: al ser un adaptador PEFT, se puede cargar con la libreria `peft` sobre el modelo base en transformers, y combinarse con vLLM (soporte de adaptadores LoRA), TGI o llama.cpp tras fusionar los pesos y convertirlos a GGUF. Ollama es viable una vez fusionado y convertido.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HumanEval | Licencia | Formato |
|---|---|---:|---:|---|---|
| Nimbus 1.1 Prime-EE (adaptador) | 7B base + 40M adaptador | No disponible | 61,6 (setup propio) | Apache 2.0 | PEFT/safetensors |
| Qwen2.5-Coder-7B-Instruct (base) | 7B | No disponible | 88,4 (cifra publicada por el fabricante) | Apache 2.0 | safetensors, GGUF |
| DeepSeek-Coder-6.7B | 6,7B | No disponible | 78,6 (cifra publicada por el fabricante) | Licencia propia | safetensors |
| Llama 3.1 8B | 8B | No disponible | 72,6 (cifra publicada por el fabricante) | Llama 3.1 Community | safetensors, GGUF |

Las cifras de HumanEval de los modelos comparados proceden de las tablas que el autor del adaptador cita en su model card, atribuidas a cada fabricante, y no son directamente comparables entre si ni con la del adaptador, segun advierte el propio autor.

## Limitaciones y advertencias

- Regresion documentada en tareas de especificaciones de imagen: tres de las seis tareas que empeoraron pertenecen a esa area, que no tenia datos de entrenamiento. Si el caso de uso principal es trabajo con imagenes o especificaciones visuales, hay que medir antes de adoptarlo.
- El adaptador no mejora el rendimiento en debugging ni en tareas de idioma segun la suite propia; el beneficio se concentra en frontend (de 45% a 75%).
- Las cifras de HumanEval (61,6) y MBPP (67,2) se obtuvieron con un setup distinto al de las cifras publicadas del modelo base, por lo que no deben interpretarse como una degradacion del modelo; el autor lo reconoce explicitamente.
- Las evaluaciones se limitaron a 400 tokens nuevos, por lo que muchas respuestas quedan truncadas y las tasas absolutas de exito son un suelo, no una medida de la capacidad real.
- La suite de 105 tareas es propia del proyecto, no un benchmark publico; los resultados no son comparables con literatura externa.
- Riesgo de alucinacion: no documentado en la informacion disponible, pero inherente a los modelos de lenguaje de este tamano.
- Sesgos conocidos: no documentados en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero el adaptador hereda las limitaciones del modelo base; conviene revisar la licencia de Qwen2.5-Coder-7B-Instruct para produccion.
- El soporte de tool calling y de agentes no esta documentado para el adaptador, aunque el modelo base lo soporte.
- El modelo tiene 25 descargas y 0 likes en el momento de la consulta, lo que indica una validacion externa muy limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AhoosAI/nimbus-1-1-prime-ee
- Benchmarks del autor: https://ahoos-ai.site/news/int-pages/nimbus-1-1-prime.html
- Pagina de modelos de AhoosAI: https://ahoos-ai.site/models/
- Sitio de AhoosAI: https://ahoos-ai.site
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct

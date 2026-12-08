# Manprot/MP-02-500M-Chat-Preview

## Resumen

MP-02-500M-Chat-Preview es un modelo de lenguaje pequeno (497.875.456 parametros, unos 500M) desarrollado por el equipo Manprot. Se trata de la version afinada para chat e instrucciones del modelo base MP-02-500M-Preview, y anade capacidad multimodal de entrada texto-imagen mediante un proyector sobre el codificador SigLIP2. Su publicacion data del 4 de diciembre de 2026 y se distribuye como modelo de investigacion temprana bajo una licencia aun sin decidir.

El modelo emplea una arquitectura de decoder autorregresivo "looped" (Looped Menro): 16 bloques unicos que se reutilizan hasta alcanzar 28 capas efectivas, con 1.536 unidades ocultas, atencion de consultas agrupadas (12 cabezas de consulta y 2 de clave-valor), SwiGLU y embeddings atados. El contexto es de 4.096 tokens y el vocabulario de 65.536 tokens. El preentrenamiento base cubre 4.34B tokens en ingles, polaco y frances.

Su relevancia es la de un banco de pruebas de investigacion: explora el paradigma de transformadores con bucles en un tamano muy contenido, anade alineacion visual con SigLIP2 y entrenamiento de tool calling mediante GRPO, todo ejecutable en hardware de consumo (unos 996 MB de pesos en BF16). No obstante, sus resultados de evaluacion publicados son muy limitados y su licencia no esta resuelta, por lo que no es apto para produccion sin una evaluacion propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder autorregresivo Looped Menro (transformador con bucles) con proyector de vision |
| Parametros totales | 497.875.456 (incluye el proyector de vision) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | no disponible (pesos en BF16; CLI en FP32 en CPU y BF16/FP16 en CUDA) |
| Idiomas soportados | ingles (en), polaco (pl), frances (fr) |
| Licencia | other / "to-be-decided" (sin decidir) |
| Formato de pesos | safetensors (implementacion PyTorch Menro incluida en el repo) |
| Bloques unicos / capas efectivas | 16 bloques unicos, 28 capas efectivas |
| Unidades ocultas | 1.536 |
| Atencion | Grouped-query attention, 12 cabezas de consulta y 2 de clave-valor |
| Vocabulario | 65.536 tokens |
| Entrada multimodal | Imagenes via codificador SigLIP2 (google/siglip2-base-patch16-384) descargado aparte |
| Tokens de preentrenamiento | 4.34B |
| Tamano del repo | 1.0 GB |

## Arquitectura y entrenamiento

El modelo es un decoder autorregresivo de tipo Looped Menro. En lugar de apilar 28 capas independientes, define 16 bloques unicos que se recorren en bucle hasta completar 28 capas efectivas, lo que reduce el numero de parametros manteniendo cierta profundidad computacional. Emplea atencion de consultas agrupadas (12 cabezas de consulta, 2 de clave-valor), activacion SwiGLU y embeddings atados entre entrada y salida. La multimodalidad se resuelve con un proyector que alinea las representaciones del codificador SigLIP2 con el espacio del modelo de lenguaje.

El entrenamiento parte del modelo base MP-02-500M-Preview, preentrenado con 4.34B tokens en 8.290 pasos. Sobre esa base se aplican varias fases: SFT de texto para chat e instrucciones (854 pasos), alineacion del proyector de vision con SigLIP2 (300 pasos), SFT de VQA con replay de texto y herramientas en la mitad de los lotes (250 pasos) y un ajuste de tool calling mediante GRPO (7 actualizaciones de parametros sobre 50 grupos). No se especifica en la informacion disponible el uso de RLHF o DPO adicionales, ni la composicion detallada del dataset de preentrenamiento.

## Capacidades

- Generacion de texto e instrucciones en ingles, polaco y frances.
- Razonamiento basico de multiples pasos y respuesta a preguntas (limitado por el tamano de 500M).
- Generacion de codigo: la model card incluye un ejemplo de escritura de una funcion Python para sumar numeros pares de una lista.
- Tool calling / function calling: emite texto de llamada a herramientas para que lo interprete una aplicacion anfitriona, ajustado mediante GRPO.
- Entrada multimodal texto-imagen: descripcion de imagenes y respuesta a preguntas visuales (VQA) mediante SigLIP2.
- Modo de esfuerzo configurable en la CLI (`--effort off`), orientado al control de razonamiento.
- No se documentan capacidades de audio ni de salida distinta de texto.

## Casos de uso

- Prototipado de asistentes conversacionales en local: con solo ~996 MB en BF16 y ejecucion en CPU o CUDA, sirve para validar flujos de chat multi-turno en equipos sin GPU dedicada.
- Investigacion sobre transformadores con bucles: permite experimentar con la reutilizacion de bloques (16 unicos, 28 efectivos) en un modelo pequeno y comparar con arquitecturas apiladas equivalentes.
- Descripcion de imagenes y VQA ligera: integrado con SigLIP2, puede usarse para etiquetado asistido o respuesta a preguntas sobre capturas y documentos escaneados en entornos de bajo recurso.
- Pruebas de tool calling en agentes: el ajuste GRPO permite evaluar pipelines de llamada a funciones (APIs, calculadoras, busquedas) en un modelo de bajo coste antes de escalar a modelos mayores.
- Generacion de codigo asistida en entornos educativos: el ejemplo de la model card (funciones Python sencillas) encaja en tutoria o autocompletado basico donde no se requiere precision de produccion.
- Experimentacion multilingue acotada: cubre ingles, polaco y frances, util para validar tecnicas de adaptacion linguistica en modelos pequenos.
- Base para fine-tuning propio: al ser un modelo de 500M con pesos safetensors y codigo PyTorch incluido, es un punto de partida manejable para tareas especificas con recursos limitados.

## Benchmarks y rendimiento

Los unicos resultados publicados en la informacion disponible son de la evaluacion ARC-Challenge (acc_norm), comparando el modelo chat con su base:

| Tarea | MP-02-500M-Chat-Preview | MP-02-500M-Preview (base) |
|---|---|---|
| ARC-Challenge (acc_norm) | 31,60 % | 29,00 % |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni de otras tareas de razonamiento, codigo o vision.

## Requisitos de hardware

- Pesos en BF16 de aproximadamente 996 MB; el repo completo ocupa 1.0 GB.
- Inferencia de texto en CPU o CUDA; la CLI usa FP32 en CPU y BF16 o FP16 en CUDA.
- La entrada de imagen requiere descargar aparte el codificador SigLIP2 (google/siglip2-base-patch16-384) e instalar `transformers>=4.51` y `pillow`.
- Cabe holgadamente en cualquier GPU de consumo (por ejemplo, RTX 3060, RTX 4060, RTX 4090) e incluso en CPU para texto.
- Despliegue: el repo incluye la implementacion PyTorch Menro y el tokenizer, y se ejecuta con `run.py`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada, por lo que la comparacion cuantitativa no esta disponible. A modo de referencia estructural:

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| MP-02-500M-Chat-Preview | ~498M | 4.096 | to-be-decided | Looped transformer, multimodal via SigLIP2, tool calling con GRPO |
| MP-02-500M-Preview (base) | ~498M | 4.096 | to-be-decided | Modelo base del que deriva, sin ajuste de chat |
| MP-01-100M-Chat | ~100M (segun nombre) | no disponible | no disponible | Modelo anterior del mismo equipo |

No se dispone de datos publicados que permitan comparar rendimiento con alternativas de otros desarrolladores.

## Limitaciones y advertencias

- Modelo de investigacion temprana: la propia model card lo califica como "early research model"; no esta validado para produccion.
- Licencia sin decidir ("to-be-decided" / "other"): no hay garantia de uso comercial y las condiciones pueden cambiar.
- Resultados de evaluacion muy escasos: solo se publica ARC-Challenge; no hay datos de MMLU, codigo, matematicas ni vision, lo que impide estimar su calidad real.
- Riesgo elevado de alucinacion y errores de razonamiento por su tamano (500M parametros) y su contexto limitado a 4.096 tokens.
- Cobertura linguistica reducida (ingles, polaco, frances); el espanol no esta soportado de forma declarada.
- La multimodalidad depende de un codificador externo (SigLIP2) que se descarga por separado, con el coste y las dependencias adicionales que ello implica.
- El tool calling se entrena con muy pocas actualizaciones (7 sobre 50 grupos), por lo que su fiabilidad es limitada.
- No se documentan sesgos conocidos ni evaluaciones de seguridad; conviene realizar auditorias propias antes de cualquier uso con usuarios.
- Sin soporte documentado para motores de inferencia estandar (vLLM, llama.cpp), lo que limita su integracion en infraestructuras de produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Manprot/MP-02-500M-Chat-Preview
- Modelo base: https://huggingface.co/Manprot/MP-02-500M-Preview
- Coleccion MP-02 Previews: https://huggingface.co/collections/Manprot/mp-02-previews-6b129ec764433d8420f7e98f
- Modelo anterior MP-01-100M-Chat: https://huggingface.co/Manprot/MP-01-100M-Chat
- Codificador SigLIP2: https://huggingface.co/google/siglip2-base-patch16-384
- Perfil del equipo Manprot: https://huggingface.co/Manprot

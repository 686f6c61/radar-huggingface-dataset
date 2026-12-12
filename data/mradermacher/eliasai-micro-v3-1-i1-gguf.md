# mradermacher/EliasAI-Micro-v3.1-i1-GGUF

## Resumen

EliasAI-Micro-v3.1-i1-GGUF es una cuantizacion en formato GGUF del modelo ETME-TECH/EliasAI-Micro-v3.1, realizada por el usuario mradermacher, conocido en Hugging Face por publicar versiones cuantizadas de modelos open source para inferencia local. El modelo base es un transformer de aproximadamente 1.006 millones de parametros (1B), orientado a conversacion y razonamiento en aleman, con etiquetas que lo vinculan a la familia Qwen3.5 y a un perfil "micro" pensado para despliegue en el borde (edge).

La relevancia de esta publicacion radica en que ofrece una bateria amplia de cuantizaciones con imatrix (IQ1_S hasta Q6_K), lo que permite ejecutar un modelo de 1B en hardware muy limitado, desde dispositivos de gama baja hasta CPU, manteniendo un equilibrio entre tamano y calidad. El repositorio ocupa 14 GB en total, pero cada fichero individual va desde 0,5 GB (IQ1_S) hasta 0,9 GB (Q6_K).

La licencia es Apache 2.0, lo que facilita su uso comercial. La informacion disponible sobre el modelo base es escasa: no se detallan datos de entrenamiento, contexto ni benchmarks, por lo que muchos campos de esta ficha se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, segun etiquetas; detalles no disponibles) |
| Parametros totales | 1.006.672.704 (aprox. 1B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-IQ3_XXS, i1-Q2_K, i1-Q3_K_S, i1-IQ3_XS, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-IQ4_NL, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K, mas fichero imatrix |
| Idiomas soportados | aleman (segun etiqueta `german`); resto no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones); el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo base ETME-TECH/EliasAI-Micro-v3.1 es un transformer de aproximadamente 1B de parametros. Las etiquetas del repositorio lo asocian a la familia Qwen3.5, lo que sugiere una arquitectura derivada de dicha familia, aunque no se confirma en la informacion disponible. Esta cuantizado por mradermacher mediante el metodo i1 (imatrix), que emplea una matriz de importancia para mejorar la calidad de las cuantizaciones de baja precision.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se detallan innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal. La model card del cuantizador se limita a listar los ficheros generados y a referenciar el modelo base.

## Capacidades

- Generacion de texto conversacional en aleman (segun etiquetas del repositorio).
- Razonamiento (etiqueta `reasoning`), presumiblemente con etiquetas think, aunque no se detalla en la informacion disponible.
- Orientado a despliegue en el borde (etiqueta `edge`) por su tamano reducido.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo se declara aleman; el resto no disponible.
- Vision, audio u otras modalidades: no disponible.

## Casos de uso

- Asistente conversacional local en aleman: con 1B de parametros y cuantizaciones de 0,5-0,9 GB, puede ejecutarse en portatiles y mini-PC para mantener conversaciones multi-turno sin conexion.
- Despliegue en dispositivos de borde: la etiqueta `edge` y el tamano reducido permiten integrarlo en Raspberry Pi o moviles mediante llama.cpp, con cuantizaciones IQ2/IQ3.
- Prototipado rapido de chatbots: al ser Apache 2.0 y formato GGUF, se puede integrar en demos con Ollama o llama.cpp sin coste de licencia.
- Filtrado y clasificacion de texto en aleman: un modelo de 1B es adecuado para tareas de etiquetado o moderacion en pipelines de bajo coste.
- Generacion de respuestas en asistentes de voz embebidos: la baja latencia esperada en hardware modesto lo hace apto para sistemas de respuesta rapida.
- Educacion y experimentacion: sirve como base para estudiar cuantizaciones imatrix y comparar calidad entre niveles IQ1 a Q6 en un modelo pequeno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: entre 0,5 GB (IQ1_S) y 0,9 GB (Q6_K) para los pesos; anadir overhead de contexto y runtime (tipicamente 0,5-1 GB adicional).
- GPU recomendadas: cualquier GPU consumer con 2 GB o mas de VRAM (GTX 1050, RTX 3050, RTX 4060); tambien CPU.
- Cabe en GPU consumer: si, en practicamente todas las GPU modernas, e incluso en iGPU.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el modelo base usa transformers.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| EliasAI-Micro-v3.1 (este) | ~1B | no disponible | Apache 2.0 | GGUF |
| Qwen3-30B-A3B-abliterated (mismo cuantizador) | 30B (MoE, 3B activos) | no disponible | no disponible | GGUF |
| Alternativas de ~1B | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento para comparar con alternativas de la misma categoria.

## Limitaciones y advertencias

- La informacion sobre el modelo base es muy escasa: no se conocen datos de entrenamiento, contexto ni evaluaciones, lo que dificulta valorar su calidad.
- Riesgo de alucinacion inherente a modelos de 1B, especialmente en cuantizaciones agresivas (IQ1, IQ2).
- Las cuantizaciones por debajo de Q4 pueden degradar notablemente la calidad; la propia model card advierte que IQ1_S es "for the desperate" y Q2_K_S es "very low quality".
- Solo se declara soporte de aleman; el rendimiento en castellano u otros idiomas no esta garantizado.
- Aunque la licencia es Apache 2.0, conviene verificar la licencia del modelo base por si impone restricciones adicionales.
- No hay evidencia de soporte de tool calling ni de agentes; no asumir estas capacidades en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/EliasAI-Micro-v3.1-i1-GGUF
- Modelo base: https://huggingface.co/ETME-TECH/EliasAI-Micro-v3.1
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/EliasAI-Micro-v3.1-GGUF
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#EliasAI-Micro-v3.1-i1-GGUF
- Solicitudes de modelos: https://huggingface.co/mradermacher/model_requests
- Grafico de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- GitHub del cuantizador: https://github.com/mradermacher

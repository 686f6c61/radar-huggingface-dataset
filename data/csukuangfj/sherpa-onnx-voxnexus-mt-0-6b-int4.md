# csukuangfj/sherpa-onnx-voxnexus-mt-0.6b-int4

## Resumen

VoxNexus MT 0.6B es un modelo de traduccion automatica neural de tipo encoder-decoder, derivado de la arquitectura t5gemma2, desarrollado por VoxNexus AI. Este repositorio concreto, publicado por csukuangfj, contiene la exportacion a ONNX del checkpoint original `voxnexusai/VoxNexus-MT-0.6B`, preparada especificamente para su uso con el runtime sherpa-onnx. El modelo resuelve el problema de traduccion multilingue en entornos de inferencia local o embebida, donde no siempre es viable desplegar un servidor con GPU dedicada.

La relevancia de esta ficha radica en que el paquete ofrece grafos ONNX de encoder y decoder con batch dinamico y caches KV explicitas, en tres precisiones (FP32, INT8 e INT4), con pesos compartidos entre ambos grafos mediante un unico fichero `shared_weights.data`. Esto reduce el tamano del repositorio a unos 0.5 GB y facilita el despliegue en CPU, dispositivos moviles o sistemas con recursos limitados. El modelo soporta las 33 variantes de idioma y escritura indicadas por la model card upstream, aunque la informacion disponible no detalla cuales son.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder tipo t5gemma2 (transformer) |
| Parametros totales | 0.6B (aproximadamente 600 millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP32, INT8, INT4 (blockwise) |
| Idiomas soportados | 33 variantes de idioma y escritura segun la model card upstream (listado no disponible) |
| Licencia | VoxNexus MT Community License 1.0, sujeta ademas a Gemma Terms of Use |
| Formato de pesos | ONNX (`encoder.onnx`, `decoder.onnx`, `shared_weights.data`) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura encoder-decoder de tipo transformer, identificada en las etiquetas como t5gemma2, lo que sugiere una variante derivada de la familia Gemma de Google adaptada al paradigma T5 de encoder-decoder para tareas de traduccion. La exportacion a ONNX genera dos grafos con batch dinamico y caches KV explicitas, de modo que la generacion autoregresiva del decoder reutiliza estados intermedios sin recalcular el encoder en cada paso. Los inicializadores identicos entre encoder y decoder se almacenan una sola vez en `shared_weights.data` y se referencian desde ambos grafos, lo que explica el reducido tamano del repositorio.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si se aplicaron tecnicas de RLHF, DPO u otras fases de alineacion. Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal. La model card unicamente describe el proceso de conversion y las variantes de precision generadas.

## Capacidades

- Traduccion automatica multilingue entre las 33 variantes de idioma y escritura soportadas por el modelo upstream.
- Generacion encoder-decoder con batch dinamico, adecuada para procesar varias frases en paralelo.
- Inferencia con caches KV explicitas, que acelera la decodificacion autoregresiva.
- Ejecucion en tres precisiones (FP32, INT8, INT4) para ajustar el equilibrio entre calidad y recursos.
- Integracion nativa con el runtime sherpa-onnx para despliegue en CPU y dispositivos embebidos.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Traduccion de documentos en local: el modelo puede traducir texto entre las variantes de idioma soportadas ejecutandose enteramente en CPU mediante sherpa-onnx, sin depender de APIs externas ni de conectividad.
- Subtitulado y doblaje en tiempo real: al ser un modelo de 0.6B en INT8 o INT4, puede integrarse en pipelines de transcripcion y traduccion de audio con latencia baja en equipos de escritorio.
- Aplicaciones moviles y embebidas: la exportacion ONNX con pesos compartidos y cuantizacion INT4 permite incluir traduccion offline en aplicaciones Android, iOS o dispositivos IoT con memoria limitada.
- Traduccion por lotes en servidores sin GPU: el batch dinamico y la variante INT8 permiten procesar volumenes moderados de texto en infraestructura solo-CPU, reduciendo costes frente a despliegues con acelerador.
- Privacidad y cumplimiento normativo: al ejecutarse localmente, el modelo evita enviar contenido sensible a servicios en la nube, lo que resulta util en sectores regulados como salud o legal.
- Evaluacion academica y prototipado: la licencia permite uso no comercial sin registro, lo que facilita su empleo en investigacion sobre traduccion automatica y en comparativas de cuantizacion FP32 frente a INT8 e INT4.
- Integracion en pipelines de sherpa-onnx: el formato de los grafos y la estructura de ficheros encajan directamente con las herramientas de sherpa-onnx, simplificando el despliegue en aplicaciones ya basadas en ese ecosistema.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 0.6B de parametros, la variante FP32 ronda los 2.4 GB de pesos, INT8 aproximadamente 0.6 GB e INT4 en torno a 0.3-0.4 GB, sin contar las caches KV.
- GPU recomendadas: no disponible; al tratarse de una exportacion ONNX para sherpa-onnx, el objetivo principal es la ejecucion en CPU.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible; el modelo puede ejecutarse en CPU, y en GPU dependeria de los proveedores de ejecucion de ONNX Runtime.
- Opciones de despliegue: sherpa-onnx (runtime principal), ONNX Runtime; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| VoxNexus MT 0.6B (esta exportacion) | 0.6B | no disponible | VoxNexus MT Community 1.0 + Gemma Terms | ONNX (FP32/INT8/INT4) | Encoder-decoder t5gemma2, 33 variantes de idioma, orientado a sherpa-onnx |
| NLLB-200 distilled 600M | 0.6B | 512 tokens | CC-BY-NC 4.0 | PyTorch, ONNX, CTranslate2 | Modelo de traduccion de Meta con 200 idiomas; uso comercial restringido |
| M2M100 418M | 418M | 1024 tokens | MIT | PyTorch, ONNX | Traduccion multilingue de Meta con licencia permisiva |
| Helsinki-NLP opus-mt (familia) | variable (decenas a cientos de millones) | variable | CC-BY 4.0 (mayoria) | PyTorch, ONNX | Modelos por par de idiomas, no multilingues en un solo checkpoint |

La comparativa se basa en caracteristicas generales conocidas de esos modelos; no se dispone de datos de rendimiento del modelo VoxNexus MT 0.6B para establecer comparaciones cuantitativas.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; al derivar de la familia Gemma, es previsible que herede sesgos de los datos de entrenamiento de dicha familia, aunque no se documentan.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; en tareas de traduccion, el riesgo se manifiesta como omisiones, adiciones o traducciones incorrectas en pares de idiomas poco representados.
- Limitaciones de contexto: la longitud de contexto no esta documentada, lo que impide garantizar el comportamiento con textos largos.
- Restricciones de licencia: los pesos no estan bajo Apache-2.0 pese a la libreria sherpa-onnx. La licencia VoxNexus MT Community 1.0 permite evaluacion y uso no comercial personal, academico y de investigacion sin registro; el uso comercial por organizaciones con ingresos anuales de hasta 1.000.000 USD requiere registro previo, y por encima de ese umbral se necesita una licencia Enterprise. Los productos comerciales deben mostrar "Powered by VoxNexus". Ademas, aplican los Gemma Terms of Use y la Gemma Prohibited Use Policy.
- Redistribucion: debe incluir copias de la licencia VoxNexus, los Gemma Terms y el NOTICE upstream, anadiendo unicamente el aviso de modelo derivado.
- Caveats para produccion: la ausencia de benchmarks publicados y de datos de contexto obliga a validar el modelo con datos propios antes de desplegarlo; la licencia dual (VoxNexus + Gemma) anade complejidad de cumplimiento.
- Idiomas: aunque se mencionan 33 variantes, no se ofrece el listado, por lo que no se puede verificar la cobertura de pares concretos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/csukuangfj/sherpa-onnx-voxnexus-mt-0.6b-int4
- Modelo original: https://huggingface.co/voxnexusai/VoxNexus-MT-0.6B
- Licencia VoxNexus MT Community 1.0: https://huggingface.co/voxnexusai/VoxNexus-MT-0.6B/blob/main/LICENSE
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Proyecto sherpa-onnx: no se proporciona enlace en la informacion disponible.

# cortex-ai-nova/NOVA-Tendo-5.5-GGUF

## Resumen

NOVA-Tendo-5.5-GGUF es la version cuantizada en formato GGUF del modelo NOVA-Tendo-5.5, desarrollado por cortex-ai-nova y publicado en Hugging Face. Se trata de un modelo de lenguaje conversacional de aproximadamente 31.200 millones de parametros (31.221.488.576 segun los metadatos del Hub) orientado a tareas de generacion de texto en ingles y chino. La cuantizacion ha sido realizada por mradermacher, un conocido autor de quants GGUF en la comunidad open source.

El modelo base esta disponible en transformers, mientras que esta variante GGUF facilita su despliegue en entornos locales mediante llama.cpp, Ollama y otras herramientas compatibles con este formato. La licencia MIT permite uso comercial sin restricciones significativas, lo que lo hace atractivo para integraciones en produccion.

La relevancia de esta ficha radica en que ofrece una alternativa cuantizada de un modelo de ~31B parametros con soporte conversacional y multilingue (ingles y chino), aunque la informacion publica disponible sobre arquitectura, entrenamiento y benchmarks es muy limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base en transformers; probable transformer decoder-only, sin confirmar) |
| Parametros totales | 31.221.488.576 (~31,2B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 (y x-f16 segun metadatos) |
| Idiomas soportados | en, zh |
| Licencia | MIT |
| Formato de pesos | GGUF (repo de 212,4 GB con multiples quants) |

## Arquitectura y entrenamiento

No se ha publicado informacion detallada sobre la arquitectura del modelo base NOVA-Tendo-5.5 en la informacion disponible. Los metadatos indican que el modelo base esta en formato transformers y que esta variante ha sido convertida a GGUF mediante el pipeline de mradermacher (quantize_version 2, output_tensor_quantised 1, convert_type hf). No se especifica si se trata de un transformer denso, un MoE o una arquitectura hibrida.

Tampoco hay datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o decodificacion especulativa. La unica informacion tecnica adicional es que el autor de los quants ofrece tambien versiones weighted/imatrix en el repositorio mradermacher/NOVA-Tendo-5.5-i1-GGUF, lo que sugiere que el modelo base es compatible con el flujo estandar de cuantizacion de llama.cpp.

## Capacidades

- Generacion de texto conversacional en ingles y chino (segun los tags del Hub: conversational, en, zh).
- Compatible con endpoints de inferencia (tag endpoints_compatible).
- No se documentan capacidades especificas de razonamiento, codigo, matematicas, vision o audio.
- No se menciona soporte de tool calling / function calling.
- No se menciona soporte de agentes ni razonamiento multi-paso.
- No se menciona modo de pensamiento (etiquetas think) ni capacidades multimodales.
- Capacidades multilingues limitadas a los idiomas declarados: ingles y chino.

## Casos de uso

- Atencion al cliente automatizada en ingles o chino: el modelo puede gestionar conversaciones multi-turno en estos dos idiomas, aunque no se dispone de datos sobre la longitud de contexto soportada, por lo que habria que validar el comportamiento con contextos largos antes de desplegarlo.
- Generacion de texto en aplicaciones de escritorio o locales: al estar disponible en GGUF, puede ejecutarse con llama.cpp u Ollama en equipos con GPU consumer, lo que permite integrarlo en herramientas de escritorio sin depender de la nube.
- Prototipado rapido de asistentes conversacionales: la licencia MIT y el formato GGUF facilitan pruebas en entornos de desarrollo sin coste de licencia.
- Traduccion y generacion bilingue ingles-chino: el soporte declarado de ambos idiomas permite usarlo en tareas de generacion o parafraseo entre estos idiomas, aunque no hay benchmarks que confirmen la calidad.
- Despliegue en entornos con recursos limitados: las cuantizaciones Q2_K (11,6 GB) y Q3_K_S (13,7 GB) permiten ejecutar el modelo en GPUs con 12-16 GB de VRAM, aunque con perdida de calidad.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece un rango amplio de quants (desde Q2_K hasta Q8_0), lo que resulta util para estudiar el impacto de la cuantizacion en la calidad de salida en un modelo de ~31B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun tamano del quant):
  - Q2_K (11,6 GB): ~12-14 GB de VRAM.
  - Q3_K_S (13,7 GB): ~14-16 GB.
  - Q3_K_M (15,1 GB): ~16-18 GB.
  - Q3_K_L (16,3 GB): ~17-19 GB.
  - IQ4_XS (17,0 GB): ~18-20 GB.
  - Q4_K_S (17,9 GB): ~19-21 GB.
  - Q4_K_M (19,0 GB): ~20-22 GB.
  - Q5_K_S (21,6 GB): ~22-24 GB.
  - Q5_K_M (22,3 GB): ~23-25 GB.
  - Q6_K (25,8 GB): ~26-28 GB.
  - Q8_0 (33,3 GB): ~34-36 GB.
- GPU recomendadas: para Q4_K_M o superiores, GPUs con 24 GB o mas (RTX 4090, RTX 3090, A5000, A6000, L40S, A100, H100). Para quants bajos (Q2_K, Q3_K_S), GPUs de 12-16 GB como RTX 3060 12GB, RTX 4070 Ti o RTX 4080.
- Cabe en consumer GPU: si, en quants bajos y medios (Q2_K a Q4_K_M) en GPUs de 12-24 GB. Los quants Q6_K y Q8_0 requieren GPUs de 24 GB o mas.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF (koboldcpp, text-generation-webui, LM Studio). No se indica soporte nativo en vLLM o TGI para esta variante GGUF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas (contexto, arquitectura, entrenamiento) que permitan una comparativa rigurosa con modelos de tamano similar. A modo orientativo, se compara con alternativas de ~30B parametros en GGUF:

| Modelo | Parametros | Contexto | Licencia | Formato GGUF | Notas |
|---|---|---|---|---|---|
| NOVA-Tendo-5.5-GGUF | ~31,2B | no disponible | MIT | Si | en, zh; sin benchmarks publicos |
| Modelos de ~30B de la familia Llama | ~30-34B | no disponible en esta ficha | licencia propia | Si | Referencia habitual de la categoria |
| Modelos de ~32B de la familia Qwen | ~32B | no disponible en esta ficha | licencia propia | Si | Alternativa multilingue en, zh |

La comparativa detallada no esta disponible por falta de datos publicos del modelo.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan, pero al ser un modelo entrenado principalmente en ingles y chino, es probable que presente sesgos culturales y linguisticos en esos idiomas y un rendimiento pobre en castellano.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad; como cualquier LLM de ~31B, existe riesgo de alucinacion, especialmente en tareas factuales.
- Limitaciones de contexto o idioma: solo se declaran ingles y chino; no hay datos sobre la longitud de contexto soportada, lo que impide garantizar su uso en tareas que requieran ventanas largas.
- Restricciones de licencia: licencia MIT, permisiva para uso comercial, pero conviene revisar la licencia del modelo base NOVA-Tendo-5.5 por si impone condiciones adicionales.
- Caveats para produccion: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere que es un modelo muy reciente o poco validado por la comunidad; no hay benchmarks publicos que respalden su calidad. Ademas, el repo ocupa 212,4 GB por incluir todos los quants, por lo que conviene descargar solo el archivo necesario.
- Las cuantizaciones Q2_K y Q3_K pueden degradar notablemente la calidad; se recomienda Q4_K_M o superior para uso en produccion.

## Enlaces

- Repositorio Hugging Face (GGUF): https://huggingface.co/cortex-ai-nova/NOVA-Tendo-5.5-GGUF
- Modelo base: https://huggingface.co/cortex-ai-nova/NOVA-Tendo-5.5
- Quants weighted/imatrix: https://huggingface.co/mradermacher/NOVA-Tendo-5.5-i1-GGUF
- Pagina de resumen de quants: https://hf.tst.eu/model#NOVA-Tendo-5.5-GGUF
- FAQ y solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de quants (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9

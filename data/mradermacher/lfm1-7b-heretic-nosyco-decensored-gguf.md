# mradermacher/LFM1.7B-heretic-nosyco-decensored-GGUF

## Resumen

LFM1.7B-heretic-nosyco-decensored-GGUF es una recuantizacion en formato GGUF del modelo dalatexcoder/LFM1.7B-heretic-nosyco-decensored, una variante "abliterated" (sin censura) del modelo LiquidAI LFM (Liquid Foundation Model) de 1.700 millones de parametros. El trabajo de cuantizacion lo firma mradermacher, un colaborador habitual de la comunidad que publica versiones GGUF de modelos populares para su uso con llama.cpp y herramientas compatibles. El modelo base parte de la familia LFM, disenada por Liquid AI para despliegue en el borde (edge) con arquitectura de tipo transformer eficiente y soporte conversacional.

El modelo hereda las etiquetas "heretic", "uncensored", "decensored" y "abliterated", lo que indica que se ha aplicado una tecnica de eliminacion de rechazos (abliteration) sobre el modelo original para reducir las negativas a responder ciertas peticiones. Ademas, el sufijo "nosyco" sugiere que se ha eliminado o reducido el comportamiento de "yes-man" o sesgo de complacencia (sycophancy) en las respuestas. El resultado es un modelo de 1.728.801.600 parametros con soporte para 16 idiomas, pensado para conversacion y despliegue ligero.

La relevancia de esta ficha radica en que ofrece una alternativa cuantizada y de bajo peso (desde 0,9 GB en Q2_K hasta 3,6 GB en f16) para ejecutar un modelo conversacional multilingue en hardware de consumo. Sin embargo, la naturaleza "decensored" implica riesgos de contenido no filtrado y una licencia restrictiva (lfm1.0) que condiciona el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia LFM, segun tags "liquid", "lfm3") |
| Parametros totales | 1.728.801.600 (1,7 B) |
| Parametros activos | no disponible (no es MoE segun la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en, ar, zh, fr, de, it, ja, ko, pt, es, vi, th, id, hi, ru, pl (16 idiomas) |
| Licencia | lfm1.0 (license: other, license_name: lfm1.0) |
| Formato de pesos | GGUF (tambien disponible el base en transformers/safetensors) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de las etiquetas "liquid", "lfm3" y "edge", que apuntan a la familia Liquid Foundation Models de Liquid AI, orientada a eficiencia en dispositivos de borde. El modelo base es un transformer de 1,7 B de parametros con soporte conversacional y multilingue (16 idiomas). No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en la informacion proporcionada.

El proceso de "abliteration" (etiquetas "heretic", "uncensored", "decensored") implica la modificacion de los pesos para eliminar direcciones de activacion asociadas a rechazos, lo que reduce la probabilidad de que el modelo se niegue a responder. El sufijo "nosyco" indica un ajuste adicional para mitigar la complacencia (sycophancy). No se especifican los detalles tecnicos de estos procesos ni los datasets empleados. La cuantizacion realizada por mradermacher es estatica (quantize_version: 2, output_tensor_quantised: 1) y se ofrece tambien una version con imatrix (i1-GGUF) en un repositorio separado.

## Capacidades

- Generacion de texto conversacional multi-turno en 16 idiomas.
- Razonamiento basico y respuesta a instrucciones (modelo conversacional).
- Capacidad multilingue amplia: ingles, arabe, chino, frances, aleman, italiano, japones, coreano, portugues, espanol, vietnamita, tailandes, indonesio, hindi, ruso y polaco.
- Comportamiento "decensored": menor probabilidad de rechazar peticiones que el modelo original rechazaria.
- Reduccion de sesgo de complacencia ("nosyco"): menor tendencia a dar la razon al usuario de forma automatica.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo "thinking" en la informacion disponible.
- Compatible con endpoints (tag "endpoints_compatible") y con la libreria transformers y llama.cpp via GGUF.

## Casos de uso

- Despliegue en dispositivos de borde: con cuantizaciones desde 0,9 GB (Q2_K) hasta 1,4 GB (Q5_K_M), el modelo cabe en Raspberry Pi, moviles de gama alta o mini-PC sin GPU dedicada, permitiendo asistentes conversacionales offline.
- Prototipado rapido de chatbots multilingues: al soportar 16 idiomas, se puede usar para validar flujos conversacionales en espanol, arabe o hindi sin necesidad de multiples modelos.
- Investigacion sobre alineacion y censura: la variante "abliterated" permite estudiar el comportamiento de modelos sin rechazos, util para analisis de sesgos y seguridad en entornos controlados.
- Generacion de texto creativo sin filtros: para escritura de ficcion, guiones o contenido donde el modelo original podria negarse, con la advertencia de revision humana obligatoria.
- Educacion e investigacion linguistica: el soporte de 16 idiomas y su tamano reducido lo hacen adecuado para experimentos de traduccion o analisis de sesgos cross-lingues en hardware asequible.
- Asistentes personales locales con llama.cpp u Ollama: integracion en aplicaciones de escritorio o moviles que requieren privacidad total (sin envio de datos a la nube) gracias a su bajo consumo de VRAM/RAM.
- Evaluacion de tecnicas de cuantizacion: el repositorio ofrece 12 variantes de cuantizacion, util para benchmarking de calidad vs. tamano en pipelines de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia segun cuantizacion:
  - Q2_K: ~0,9 GB
  - Q3_K_S / Q3_K_M: ~1,0 GB
  - Q3_K_L / IQ4_XS: ~1,1 GB
  - Q4_K_S / Q4_K_M: ~1,2 GB
  - Q5_K_S: ~1,3 GB
  - Q5_K_M: ~1,4 GB
  - Q6_K: ~1,5 GB
  - Q8_0: ~1,9 GB
  - f16: ~3,6 GB
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM para cuantizaciones Q4/Q5 (GTX 1650, RTX 3050, RTX 4060, etc.). Para f16 se recomienda al menos 4 GB (GTX 1050 Ti, RTX 3050). En A100/H100 no tiene sentido por su tamano, salvo para servir muchas instancias.
- Cabe en GPU consumer: si, practicamente en cualquier GPU moderna e incluso en CPU con RAM suficiente.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, y cualquier runtime compatible con GGUF. El modelo base (safetensors) se puede usar con transformers y presumiblemente con vLLM/TGI si el modelo base lo soporta (no confirmado).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM1.7B-heretic-nosyco-decensored-GGUF | 1,7 B | no disponible | 16 | lfm1.0 (other) | GGUF + safetensors |
| Qwen2.5-1.5B-Instruct | 1,5 B | 32 K (tipico) | multilingue | Apache 2.0 | GGUF + safetensors |
| Llama-3.2-1B-Instruct | 1,2 B | 128 K | multilingue | Llama 3.2 | GGUF + safetensors |
| SmolLM2-1.7B-Instruct | 1,7 B | 8 K (tipico) | ingles principalmente | Apache 2.0 | GGUF + safetensors |

Nota: los datos de contexto y licencia de los modelos comparables son orientativos y pueden variar; no se dispone de benchmarks comparativos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo "decensored"/"abliterated": no aplica filtros de seguridad, por lo que puede generar contenido ofensivo, ilegal o danino. No apto para produccion orientada al publico sin moderacion adicional.
- Riesgo elevado de alucinacion: al ser un modelo de 1,7 B, su capacidad de razonamiento y factualidad es limitada en comparacion con modelos mayores.
- Licencia lfm1.0: restrictiva; es necesario revisar los terminos exactos antes de cualquier uso comercial. La licencia se hereda del modelo base de Liquid AI.
- Longitud de contexto no documentada: no se puede garantizar el rendimiento en conversaciones largas.
- El proceso de abliteration puede degradar capacidades generales (razonamiento, coherencia) respecto al modelo original.
- No se documentan capacidades de tool calling, agentes ni vision; no asumir su disponibilidad.
- El modelo base es una modificacion de la comunidad (dalatexcoder), no oficial de Liquid AI; no hay garantias de calidad ni soporte.
- Fecha de creacion futura (2026-11-30) en los metadatos: verificar la integridad y procedencia de los archivos antes de usarlos en produccion.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/mradermacher/LFM1.7B-heretic-nosyco-decensored-GGUF
- Modelo base: https://huggingface.co/dalatexcoder/LFM1.7B-heretic-nosyco-decensored
- Cuantizaciones con imatrix: https://huggingface.co/mradermacher/LFM1.7B-heretic-nosyco-decensored-i1-GGUF
- Pagina de overview del autor: https://hf.tst.eu/model#LFM1.7B-heretic-nosyco-decensored-GGUF
- FAQ y peticiones de modelos: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- nethype GmbH: https://www.nethype.de/

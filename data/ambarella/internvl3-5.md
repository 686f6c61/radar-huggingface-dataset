# Ambarella/InternVL3.5

## Resumen

InternVL3.5 es una familia de modelos multimodales vision-lenguaje desarrollada por OpenGVLab (la model card del repositorio de Ambarella remite a los pesos originales publicados por OpenGVLab) y empaquetada por Ambarella para despliegue en sus SoC de vision encarnada. El objetivo del repositorio es ofrecer conversiones optimizadas de la familia InternVL3.5 (variantes de 1B, 2B, 4B y una variante MoE de 20B-A4B) listas para ejecutarse en los chipset X7, CV7, CV72, CV75 y N1-655 mediante el SDK Cooper de Ambarella.

La arquitectura combina un codificador visual con un modelo de lenguaje y procesa imagenes a una resolucion de 3x448x448. El repositorio ocupa 61,7 GB, lo que refleja las multiples conversiones por plataforma y cuantizacion (4 y 8 bits en el caso de la variante 20B-A4B). El modelo original se publico en agosto de 2025 segun el paper arXiv:2508.18265, y el paquete de Ambarella es relevante porque demuestra la ruta práctica para llevar un VLM de un rango de parametros a sistemas de borde con presupuesto de computo limitado.

No hay informacion detallada en la model card sobre longitud de contexto, datos de entrenamiento concretos, benchmarks o licencia; los apartados correspondientes se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM: codificador visual + modelo de lenguaje; variante 20B-A4B con LLM MoE disperso |
| Parametros totales | 1B / 2B / 4B / 20B (según variante); la MoE tiene 20B totales |
| Parametros activos | 4B en la variante 20B-A4B (denominacion A4B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Packaged por Ambarella: 4-bit weights y 8-bit weights (solo variante 20B-A4B); reduccion interna por SoC no detallada |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`library_name: pytorch`); paquetes `.tar.gz` por dispositivo |
| Resolucion visual | 3x448x448 |
| Plataformas de despliegue | Ambarella X7, CV7, CV72, CV75, N1-655 |
| SDK requerido | Cooper SDK 3.0.0 + Shepherd 1.6.14 (o Cooper Foundry 3.0) |

## Arquitectura y entrenamiento

La model card describe la familia como modelos vision-lenguaje que integran estrechamente un codificador visual con un modelo de lenguaje para comprensión imagen-texto unificada. En la variante 20B-A4B (InternVL3.5-GPT-OSS-20B-A4B-Preview) el codificador visual de InternVL3.5 se empareja con un LLM de mezcla de expertos dispersa, de modo que solo una fraccion de los parametros se activa por token. Las variantes 1B, 2B y 4B son modelos densos de menor tama\(\~no\). Todas procesan imagen a resolucion 3x448x448.

No hay informacion en la model card sobre volumen de tokens de entrenamiento, composicion del dataset, tecnicas de alineacion (RLHF, DPO) ni innovaciones especificas del entrenamiento. El unico dato tecnico de referencia es el paper arXiv:2508.18265, que no se ha podido extraer en esta ficha. Tampoco se detallan los esquemas de cuantizacion internos usados por Cooper más alla de los sufijos 4-bit y 8-bit en los paquetes de la variante 20B-A4B.

## Capacidades

- Comprension multimodal imagen-texto con resolucion 3x448x448.
- Razonamiento multimodal y respuesta a preguntas visuales (VQA).
- Comprension de documentos e imagenes (incluida la variante 4B orientada a document/image intelligence).
- Generacion de texto condicionada por imagen (image-grounded generation).
- Asistentes visuales y dialogo con imagen.
- Aplicaciones de analisis visual y vision-language analytics.
- Despliegue en dispositivos de borde con SoC Ambarella, sin GPU externa (segun el catalogo de modelos por dispositivo).
- Tool calling / function calling: no disponible en la informacion.
- Modo de razonamiento o thinking mode: no disponible en la informacion.
- Capacidades de audio: no disponible.

## Casos de uso

- Camaras de seguridad y videovigilancia en chip: las variantes 1B y 2B caben en los SoC X7 y CV7/CV72/CV75, permitiendo describir escenas o etiquetar eventos directamente sobre el dispositivo sin enviar imagen a la nube.
- Asistente visual en dispositivos de borde: el modelo 1B esta disenado para latencia baja en tareas de asistencia visual; podria usar el paquete X7 o CV75 en aplicaciones de camara inteligente.
- Lectura y analisis de documentos: la variante 4B apunta a document/image intelligence y QA visual de mayor precision, adecuada para OCR asistido y extraccion de campos en entornos controlados.
- Analitica visual empresarial: el 20B-A4B, con 4B de parametros activos, es el candidato natural para analisis de escena y documentos en produccion con presupuesto de computo moderado.
- Aplicaciones de monitoring con N1-655: los paquetes N1-655 (que incluyen cuantizaciones 4 y 8 bits para el 20B-A4B) permiten razonamiento multimodal sobre ese SoC.
- Prototipado sobre targets Ambarella: los paquetes tar.gz y el SDK Cooper 3.0.0 + Shepherd 1.6.14 ofrecen una ruta reproducible para desplegar el modelo original de OpenGVLab en hardware de vision.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Plataformas de ejecucion: SoC de Ambarella X7, CV7, CV72, CV75 y N1-655. La model card no detalla memoria, latencia ni throughput por dispositivo.
- La variante 20B-A4B incluye paquetes 4-bit y 8-bit explicitamente para N1-655; las variantes 1B, 2B y 4B se distribuyen como paquetes tar.gz por dispositivo sin especificar cuantizacion.
- Requisitos de VRAM para GPU no indicados: la model card no menciona uso en A100, H100 ni RTX 4090, aunque el sufijo `pytorch` sugiere que el modelo original de OpenGVLab es ejecutable con frameworks PyTorch estandar.
- Opciones de despliegue indicadas: Cooper SDK 3.0.0 y Cooper Foundry 3.0 con Shepherd 1.6.14, exclusivamente para los SoC Ambarella listados. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI en esta model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| InternVL3.5 (este repo, Ambarella) | 1B / 2B / 4B / 20B-A4B | no disponible | no disponible | no disponible | Ambarella SoC via Cooper SDK |
| InternVL3.5-1B/2B/4B/20B-A4B (OpenGVLab) | iguales | no disponible | no disponible | no disponible | HF OpenGVLab |
| Otros VLM compactos (p.ej., familias Qwen-VL, PaliGemma, Phi-Vision) | no disponibles en esta fuente | no disponible | no disponible | no disponible | no disponible |

La informacion proporcionada no permite comparar con benchmarks verificables ni con otros modelos. La unica diferencia documentada es el empaquetado especifico por dispositivos Ambarella y el SDK Cooper/Shepherd.

## Limitaciones y advertencias

- Licencia no indicada en la model card del repositorio de Ambarella; verificar en OpenGVLab/InternVL3_5 antes de cualquier uso comercial.
- Idiomas soportados no declarados; no asumir multilingue sin comprobar la model card original.
- Longitud de contexto no declarada, lo que impide acotar la ventana segura para dialogo multi-turno o documentos largos.
- Riesgo de alucinacion: como VLM generativo, el modelo puede producir texto visualmente plausible pero no grounded; no hay datos publicados sobre tasas de alucinacion en esta ficha.
- Dependencia de plataforma: los paquetes tar.gz estan limitados a los SoC X7, CV7, CV72, CV75 y N1-655; no son portables a GPU ni a CPUs genericas sin recompilacion.
- Requiere Cooper SDK 3.0.0 (o Cooper Foundry 3.0) y Shepherd 1.6.14, lo que an\(\~nade\) una dependencia de software propietario.
- La resolucion visual fijada en 3x448x448 implica un limite de detalle para imagenes muy grandes o texto muy peque\(\~no\).
- El repositorio de Ambarella tiene solo 44 descargas y 0 likes en el momento de la consulta; la actividad y el soporte no estan garantizados.
- La variante 20B-A4B se etiqueta como Preview, lo que sugiere que puede cambiar sin aviso.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Ambarella/InternVL3.5
- Paper: https://arxiv.org/abs/2508.18265
- Repositorio de referencia InternVL: https://github.com/OpenGVLab/InternVL
- Pesos originales InternVL3.5-1B: https://huggingface.co/OpenGVLab/InternVL3_5-1B-HF
- Pesos originales InternVL3.5-2B: https://huggingface.co/OpenGVLab/InternVL3_5-2B-HF
- Pesos originales InternVL3.5-4B: https://huggingface.co/OpenGVLab/InternVL3_5-4B-HF
- Pesos originales InternVL3.5-GPT-OSS-20B-A4B-Preview: https://huggingface.co/OpenGVLab/InternVL3_5-GPT-OSS-20B-A4B-Preview-HF
- SDK Cooper / Shepherd: https://github.com/Ambarella-Inc/cooper-shepherd
- Paquetes del repositorio:
  - https://huggingface.co/Ambarella/InternVL3.5/blob/main/x7_internvl_3.5_1B.tar.gz
  - https://huggingface.co/Ambarella/InternVL3.5/blob/main/cv7_internvl_3.5_1B.tar.gz
  - https://huggingface.co/Ambarella/InternVL3.5/blob/main/cv72_internvl_3.5_1B.tar.gz
  - https://huggingface.co/Ambarella/InternVL3.5/blob/main/cv75_internvl_3.5_1B.tar.gz
  - https://huggingface.co/Ambarella/InternVL3.5/blob/main/n1-655_internvl_3.5_2B.tar.gz
  - https://huggingface.co/Ambarella/InternVL3.5/blob/main/x7_internvl_3.5_2B.tar.gz
  - https://huggingface.co/Ambarella/InternVL3.5/blob/main/cv7_internvl_3.5_2B.tar.gz
  - https://huggingface.co/Ambarella/InternVL3.5/blob/main/cv72_internvl_3.5_2B.tar.gz
  - https://huggingface.co/Ambarella/InternVL3.5/blob/main/n1-655_internvl_3.5_4B.tar.gz
  - https://huggingface.co/Ambarella/InternVL3.5/blob/main/x7_internvl_3.5_4B.tar.gz
  - https://huggingface.co/Ambarella/InternVL3.5/blob/main/cv7_internvl_3.5_4B.tar.gz
  - https://huggingface.co/Ambarella/InternVL3.5/blob/main/cv72_internvl_3.5_4B.tar.gz
  - https://huggingface.co/Ambarella/InternVL3.5/blob/main/n1-655_internvl_3.5_20B_A4B_4bit.tar.gz
  - https://huggingface.co/Ambarella/InternVL3.5/blob/main/n1-655_internvl_3.5_20B_A4B_8bit.tar.gz

# bomllm/turbo-thai-config

## Resumen

`bomllm/turbo-thai-config` es un repositorio de configuracion y documentacion de infraestructura publicado por el usuario `bomllm` bajo licencia MIT, orientado al despliegue autoalojado de modelos LLM con enfasis en tailandes. No es un modelo de pesos en sentido estricto: el tamano del repositorio es de 0.0 GB, la libreria declarada es `mlx` y la ficha tecnica del autor describe una flota de ocho maquinas con Ollama, LiteLLM, Open WebUI y Qdrant, junto con las recetas de configuracion y los parametros de generacion bloqueados de esa flota.

El punto de partida declarado es el modelo base `DavidAU/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NM-DAU`. Segun la documentacion del repositorio, la flota ha migrado en produccion a `OpenThai2.2-Qwen4-35b-a3b` (iApp Technology, formato NVFP4 sobre MLX), con un rendimiento medido de 61.0 tok/s de mediana en chat tailandes frente a 26.7 tok/s del modelo de 27B anterior, y latencia p95 de 109.3 s frente a 207.7 s en la tarea de escritura.

Su relevancia es de tipo operativo: documenta con cifras de trafico real (18-25 de diciembre de 2026) el coste, la latencia, las tasas de fuga de caracteres chinos en respuestas tailandesas (0 de 4,558 frente a 103 de 5,856) y las reglas de configuracion necesarias para sostener un stack de inferencia en hardware local. Quien busque pesos descargables o resultados de benchmarks academicos no los encontrara aqui; quien busque una plantilla de despliegue reproducible con esas advertencias, si.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (repositorio de configuracion; modelo base declarado basado en la familia Qwen) |
| Parametros totales | No disponible (el modelo base declarado tiene 27B; el modelo en produccion tiene 35B) |
| Parametros activos | No disponible (el modelo en produccion se declara como A3B, es decir, 3B activos; el repositorio no lo confirma para el modelo base) |
| Longitud de contexto | 16384 tokens en produccion (`num_ctx 16384`, antes 8192); `num_predict 8192` |
| Tipos de cuantizacion | NVFP4 (MLX), GGUF Q4_K_M (nivel Pro); el repositorio no lista todas las variantes |
| Idiomas soportados | Tailandes (`th`) e ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | No disponible en este repositorio (0.0 GB); la flota usa MLX y GGUF |

## Arquitectura y entrenamiento

El repositorio no incluye pesos ni detalla el procedimiento de entrenamiento del modelo base. La informacion disponible corresponde a la arquitectura del sistema de despliegue: una flota de ocho maquinas con mas de 1200 GB de RAM y ocho GPU, interconectadas mediante Tailscale, con exposicion HTTPS publica mediante Cloudflare Tunnel y todas las claves de API protegidas. La capa de servicio se compone de Ollama 0.40.24 en el nodo Mac, LiteLLM 1.113.7 y Valkey 9.1.5 en el nodo C2, Qdrant 1.20.4 en AM4 y Docker 29.10.2 en C2, UA, AM4 y CB1.

La innovacion tecnica documentada es de operacion, no de arquitectura del modelo: `keep_alive` fijado a `"24h"` en toda la flota (nunca `-1`), reanudacion de flujo en el gateway rc3 que reduce la tasa de corte de caracteres Han a 0 de 272 frente a un 13.97 % en la version anterior, busqueda web desactivada por defecto en tres capas (preset del modelo, valor por defecto de administrador y herramientas integradas) y valores de muestreo bloqueados en `GOD_CONFIG.md`. No se reporta informacion sobre composicion del dataset, numero de tokens de entrenamiento ni uso de RLHF o DPO.

## Capacidades

- Generacion de texto en tailandes e ingles, con control explicito de fuga de caracteres chinos en respuestas tailandesas (0 de 4,558 respuestas en la medicion de produccion).
- Escritura de documentos largos: la tarea `bom-writer` opera con `num_ctx 16384` y `num_predict 8192`, con latencia p95 medida de 109.3 s.
- Chat conversacional de produccion servido por API con nombre de modelo estable (`qwen38-uni`), de modo que el cambio de modelo subyacente no obliga a modificar clientes.
- Borradores locales de codigo: la documentacion reporta pruebas con MiMo-V2.6 Q4 (9B) en el mismo Mac Mini, y codificacion de produccion en la nube con GLM-5.3 (puntuacion 71/72 en su benchmark), aunque este ultimo no reside en el hardware local.
- Generacion de imagenes (ComfyUI con FLUX), sintesis de voz en tailandes (SiangTTS) y musica (YuE2 y ACE-Step) en un nodo i9 con dos RTX 5060 Ti.
- Enrutado y control de acceso mediante LiteLLM, con todas las claves de API protegidas.
- No se documenta soporte de tool calling, function calling, modo de razonamiento, vision ni audio en el modelo base declarado.

## Casos de uso

- Atencion al cliente en tailandes autoalojada: el stack sirve chat multi-turno con ventana de 16384 tokens a 61.0 tok/s de mediana, lo que permite sostener conversaciones con contexto amplio sin coste por token, con el gasto reducido a unos 0.54 USD diarios de electricidad medidos.
- Escritura asistida de documentos largos: la tarea `bom-writer` con `num_predict 8192` cubre la generacion de textos extensos; conviene anadir reintento automatico porque aproximadamente 1 de cada 100 respuestas largas se repite hasta el limite de longitud y se descarta en el pipeline.
- Sustitucion de API en la nube sin tocar clientes: al mantener estable el nombre `qwen38-uni` en LiteLLM, un equipo puede cambiar de modelo subyacente sin recompilar integraciones, lo que reduce el riesgo de migracion.
- Reproduccion de un stack de inferencia local completo: las recetas de `HOWTO.md` (comandos de descarga de Ollama, barridos diarios y recetas de incidentes §3.8-§3.17) sirven como plantilla para montar una flota domestica con Ollama, LiteLLM, Open WebUI y Qdrant.
- Auditoria de calidad linguistica en tailandes: el repositorio aporta una metodologia concreta para medir la fuga de caracteres Han en respuestas tailandesas, aplicable como test de regresion en cualquier despliegue de modelos asiaticos.
- Pipeline multimodal autoalojado en periferia: el nodo con dos RTX 5060 Ti cubre imagen, voz y musica sin salida a la nube, adecuado para entornos donde los datos no deben salir de la red local.
- Planificacion de capacidad en hardware Apple Silicon: las cifras de un Mac Mini M4 Pro de 48 GB a 61 tok/s permiten dimensionar despliegues equivalentes antes de comprar hardware.

## Benchmarks y rendimiento

| Metrica | TURBO-Fable 27B | OpenThai 2.2 |
|---|---|---|
| Velocidad mediana en `thai-chat` | 26.7 tok/s | 61.0 tok/s |
| Latencia p95 en `bom-writer` | 207.7 s | 109.3 s |
| Respuestas con caracter chino | 103 de 5,856 | 0 de 4,558 |
| Cuestionario interno de 100 preguntas | 96 | 92 (build Q4_K_M en CPU, antes del cambio) |

Datos medidos sobre trafico real del 18 al 25 de diciembre de 2026, comparados con la semana anterior, en un Mac Mini M4 Pro de 48 GB. El repositorio no publica resultados de MMLU, HumanEval, GSM8K ni otros benchmarks academicos. Tampoco se detalla el metodo de evaluacion del cuestionario interno, por lo que el dato 96 frente a 92 debe tratarse como indicativo.

## Requisitos de hardware

- Inferencia de referencia: Mac Mini M4 Pro con 48 GB de memoria unificada, sirviendo el modelo de 35B en NVFP4 con MLX a 61.0 tok/s de mediana.
- Modelo base declarado de 27B: la documentacion lo situa en el mismo nodo Apple Silicon; no se especifica el formato exacto ni la memoria consumida.
- Nodo multimodal: i9 con dos RTX 5060 Ti para ComfyUI y FLUX, sintesis de voz y musica.
- Flota completa: ocho maquinas, mas de 1200 GB de RAM totales y ocho GPU.
- Despliegue: Ollama 0.40.24 (con soporte MLX), LiteLLM 1.113.7, Valkey 9.1.5, Qdrant 1.20.4 y Docker 29.10.2. El nivel Pro distribuye GGUF Q4_K_M en todas las plataformas.
- No se han publicado mediciones de VRAM por cuantizacion ni resultados de vLLM, TGI o llama.cpp en la informacion disponible.
- Se anuncia como proximo nodo una Mac Studio M5 Ultra de 512 GB, con entrega prevista para finales de enero de 2027.

## Comparativa con modelos similares

| Aspecto | bomllm/turbo-thai-config | OpenThai2.2-Qwen4-35b-a3b (iApp) | DavidAU/Qwen3.8-27B-TURBO-Fable |
|---|---|---|---|
| Tipo | Repositorio de configuracion | Modelo con pesos | Modelo con pesos |
| Parametros | No disponible | 35B totales, 3B activos (A3B) | 27B |
| Contexto | 16384 en produccion | No disponible | No disponible |
| Rendimiento medido | No aplica | 61.0 tok/s, 0 fugas Han de 4558 | 26.7 tok/s, 96/100 cuestionario, 103 fugas de 5856 |
| Licencia | MIT | No disponible en esta informacion | No disponible en esta informacion |
| Disponibilidad | Repositorio de 0.0 GB en Hugging Face | Enlace a Hugging Face en la documentacion | Modelo base declarado |

La comparativa es necesariamente desigual porque el repositorio analizado no contiene pesos. Frente al modelo de 27B, el de 35B A3B ofrece mayoria de velocidad y menor latencia a costa de 4 puntos en el cuestionario interno y de un 1 % de respuestas largas degeneradas.

## Limitaciones y advertencias

- El repositorio tiene 0.0 GB y no contiene pesos descargables: no puede ejecutarse como modelo directamente.
- El modelo base declarado incluye en su nombre los terminos "Heretic" y "Uncensored", lo que sugiere la eliminacion de mecanismos de rechazo; no hay documentacion sobre el impacto en seguridad, sesgos o cumplimiento normativo.
- Licencia MIT declarada para el repositorio, pero las condiciones del modelo base y del modelo en produccion no se especifican en la informacion disponible; conviene verificarlas antes de uso comercial.
- Aproximadamente 1 de cada 100 respuestas largas del modelo en produccion se repite hasta el limite de longitud; el autor las descarta y reescribe, lo que exige logica de reintento en el cliente.
- El modelo en produccion obtuvo una puntuacion inferior en el cuestionario interno (92 frente a 96), por lo que la migracion no es uniformemente mejor en calidad.
- La ventana de contexto efectiva baja a 8192 tokens si no se fija `num_ctx 16384`; la documentacion insiste en fijar `keep_alive "24h"` y no `-1`.
- La busqueda web esta desactivada por defecto en tres capas, lo que puede sorprender a quien espere capacidad de recuperacion externa.
- Cobertura linguistica limitada a tailandes e ingles; no hay datos sobre otros idiomas.
- La informacion proviene del propio autor y no ha sido verificada de forma independiente; las cifras son de produccion propia, no de evaluaciones reproducibles.
- Descargas registradas: 0; el proyecto tiene un unico "like" y la ficha tecnica se actualiza con mucha frecuencia, lo que indica un proyecto personal en evolucion activa y con riesgo de cambios incompatibles.

## Enlaces

- Hugging Face: https://huggingface.co/bomllm/turbo-thai-config
- Modelo base declarado: https://huggingface.co/DavidAU/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NM-DAU
- Modelo en produccion (iApp Technology): https://huggingface.co/iapp/OpenThai2.2-Qwen4-35b-a3b
- Repositorio del proyecto: https://github.com/siamcafe/bomllm
- Imagenes de portada citadas en la model card: https://raw.githubusercontent.com/siamcafe/bomllm/main/images/poster_v19.png y https://raw.githubusercontent.com/siamcafe/bomllm/main/images/bomllm_promo_00001_.png
- Documentacion interna referenciada (sin URL directa en la informacion disponible): `BLUEPRINT.md`, `HOWTO.md`, `GOD_CONFIG.md`

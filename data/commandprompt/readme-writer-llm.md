# CommandPrompt/readme-writer.llm

## Resumen

`readme-writer.llm` es un paquete de agente publicado por CommandPrompt bajo el identificador `CommandPrompt/readme-writer.llm`. No contiene pesos de modelo: es un archivo zip de 7.636 bytes que sigue la propuesta de formato **llm/1 v0.3 (DRAFT)**, descrito como "un zip que es un directorio de modelo OpenSSF Model Signing (OMS)". Su funcion declarada es escribir un `README.md` claro para los archivos presentes en `/workspace`: que es cada cosa, como se usa y que contiene.

El modelo base referenciado es **LiquidAI/LFM3-1.7B-GGUF** en la revision `cd0c74c575b5c416f3011b5b4c298077f26ca8c2`, con el archivo `LFM3-1.7B-Q4_K_M.gguf` (1.099.627.808 bytes) fijado por hash sha256. El paquete no incluye los pesos: solo los ancla mediante `model.sha256`, y el usuario debe descargarlos del repositorio original de LiquidAI. El runtime apuntado es un modulo WebGPU (`Lfm3ForCausalLM.js`) alojado en un Space estatico de Hugging Face.

La relevancia de este artefacto es mas de formato y de cadena de custodia que de capacidad de modelado: propone un contenedor firmado (OMS v1.0 en modo clave, con predicado `predicate.ae`), grants de solo restriccion, recibos de ejecucion y una ontologia JSON-LD (`llm-context.jsonld`). El diseno explicita que la autoridad permanece en el humano (`HUMAN://ROOT`) y que toda escritura se trata como propuesta que requiere sellado humano. La licencia del paquete es MIT (Copyright 2026 CLI.LLC), mientras que los pesos del modelo base conservan la LFM Open License v1.0 de LiquidAI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el paquete no incluye pesos; el modelo base es LFM3 de LiquidAI, familia LFM, sin detalles de arquitectura en la informacion proporcionada) |
| Parametros totales | 1,7 B (heredados del modelo base LFM3-1.7B) |
| Parametros activos | no aplica (no se indica que el modelo base sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF) en el pin del modelo base; no se listan otras |
| Idiomas soportados | en (ingles) |
| Licencia | MIT para el paquete `.llm`; LFM Open License v1.0 (lfm1.0, `license: other`) para los pesos del modelo base |
| Formato de pesos | no incluidos en el repositorio; el pin apunta a GGUF (`LFM3-1.7B-Q4_K_M.gguf`). El paquete es un zip con firma OMS, `llm.json`, grants, memoria, recibos y viewport |
| Tamano del paquete | 7.636 B (`readme-writer.llm`) |
| Identidad llm/1 | `llm:a0ddfac54b0e47e8` |
| Version de formato | llm/1 v0.3 (DRAFT) |
| Firma | OMS v1.0, modo clave; clave P-256 (SPKI sha256 `95b744fa404f0c490ddfbaed7a1a59c588426b30cd87dc60f09a6eacb764d5a1`) |
| Herramientas | `read`, `ls`, `write` |
| Permisos | `read:workspace/`, `propose-write:workspace/README.md`; red: ninguna; maximo 6 rondas; coste 0 USD |
| Libreria | ae-llm |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

El artefacto no es un modelo entrenado, sino un contenedor de agente que fija un modelo base externo. La arquitectura efectiva de generacion corresponde a LFM3-1.7B de LiquidAI en cuantizacion Q4_K_M (GGUF), ejecutado mediante un runtime WebGPU (`Lfm3ForCausalLM.js`) cuyo hash sha256 se especifica en la model card. No se proporcionan detalles sobre la arquitectura interna de LFM3 (tipo de transformer, atencion, composicion del dataset, numero de tokens de entrenamiento ni si hubo RLHF/DPO) en la informacion disponible.

La innovacion tecnica del paquete es el formato llm/1: un zip que se valida como directorio de modelo OMS, con firma Sigstore (bundle in-toto v1, predicado v1.0 mas `predicate.ae`), descripcion JSON-LD contra la ontologia ae y un conjunto de grants de solo restriccion (`restrict_only: true`). El agente opera con un maximo de 6 rondas, sin acceso a red, y toda escritura o edicion se emite como propuesta; el agente se detiene en `WAITING_FOR_HUMAN` y el humano (`HUMAN://ROOT`) sella el resultado. El paquete incluye `memory/persona.json` y `source.llm0.json` (bundle llm/0 original), `receipts.jsonl` con el recibo genesis `LLM://PACK` y un `viewport/index.html` estatico sin scripts. Nunca incluye claves, sellos, tokens, sesiones, secretos ni pesos.

## Capacidades

- Generacion de documentacion: redacta un `README.md` para los archivos de `/workspace`, describiendo que es el proyecto, como usarlo y que contiene.
- Inspeccion de ficheros: dispone de las herramientas `read` (lectura) y `ls` (listado) limitadas a `workspace/`.
- Escritura supervisada: la herramienta `write` solo puede emitir propuestas sobre `workspace/README.md`, sujetas a sellado humano.
- Ejecucion acotada: maximo 6 rondas por sesion, sin acceso a red y con coste declarado de 0 USD.
- Flujo con intervencion humana: el agente se detiene en `WAITING_FOR_HUMAN` antes de cualquier escritura efectiva.
- Verificacion criptografica: firma OMS v1.0 y comprobacion del predicado `predicate.ae` contra `llm.json`.
- Idioma: ingles (`en`) segun los metadatos del repositorio.
- No se declaran capacidades de razonamiento multi-paso abierto, tool calling generico, vision, audio ni modo thinking.

## Casos de uso

- Documentacion automatica de repositorios pequenos: el agente lista y lee los archivos de `/workspace` y propone un `README.md` con la descripcion del contenido, adecuado para proyectos con estructura sencilla y sin requisitos de red.
- Estandarizacion de READMEs en equipos: al fijar el modelo base por hash y limitar la escritura a `workspace/README.md`, permite generar borradores homogeneos que un revisor humano sella, util en flujos con revision obligatoria.
- Entornos air-gapped o de coste cero: al no requerir red y declarar coste 0 USD, encaja en pipelines internos donde no se permite salida a Internet ni facturacion por API.
- Verificacion de cadena de suministro de artefactos: el paquete sirve como ejemplo practico de firma OMS y predicado ae; util para equipos que evaluan firmar sus propios contenedores de agente con Sigstore.
- Auditoria de propuestas de escritura: los recibos (`receipts.jsonl`) y los grants de solo restriccion permiten reconstruir que se propuso y que se sello, aplicable en revisiones de cambios documentales.
- Prototipado de agentes con autoridad humana explicita: el patron `HUMAN://ROOT` y `WAITING_FOR_HUMAN` sirve de referencia para disenar agentes que nunca aplican cambios sin aprobacion, por ejemplo en documentacion regulada.
- Formacion y demos del formato llm/1: el paquete, junto con `ae_oms.py` y el Space `llm.store`, permite reproducir el proceso de verificacion (`model_signing verify` mas `ae_oms.py check`) en talleres o pruebas internas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Como referencia, el pin es un GGUF Q4_K_M de 1.099.627.808 bytes (aproximadamente 1,02 GiB), lo que sugiere que el modelo base de 1,7 B en Q4_K_M puede ejecutarse en GPUs consumer con holgura, aunque no se confirma en la informacion proporcionada.
- GPU recomendadas: no disponible. El runtime indicado es WebGPU (`Lfm3ForCausalLM.js`), lo que apunta a ejecucion en navegador sobre GPU compatible con WebGPU; no se listan modelos concretos (A100, H100, RTX 4090, etc.).
- Cabe en GPU consumer: probablemente si, por el tamano del GGUF Q4_K_M, pero no confirmado en la documentacion.
- Opciones de despliegue: runtime WebGPU del Space `webml-community-lfm3-1-7b-webgpu-pi`; el modelo base, al ser GGUF, es compatible en principio con llama.cpp u otros runners GGUF, aunque no se documenta en la model card. No se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: no disponible.
- Requisitos de verificacion: `model-signing==1.1.1`, `certifi`, `pyopenssl`; el paquete en si ocupa 7.636 B y no requiere GPU para verificarse.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| readme-writer.llm (CommandPrompt) | 1,7 B (base LFM3) | no disponible | Paquete llm/1 firmado + pin GGUF Q4_K_M | MIT (paquete) / LFM Open License v1.0 (pesos) | Agente de documentacion con grants restrict-only y sellado humano |
| LiquidAI/LFM3-1.7B-GGUF | 1,7 B | no disponible | GGUF | LFM Open License v1.0 | Modelo base de proposito general; sin capa de agente ni firma OMS |
| Contenedores de agente convencionales (p. ej., configuracion de agente mas pesos) | variable | variable | variable | variable | No suelen incluir firma OMS ni ontologia JSON-LD; la comparacion detallada no esta disponible en la informacion proporcionada |

No se dispone de datos de rendimiento para establecer una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- El repositorio no contiene pesos: sin descargar `LiquidAI/LFM3-1.7B-GGUF` en la revision fijada y verificar `model.sha256`, el agente no puede ejecutarse.
- El formato llm/1 v0.3 es un borrador propuesto por el autor (`SPEC-llm1-v0.3.md`); no es un estandar consolidado y puede cambiar.
- La clave de firma es una "Hark release key" de llm.store, no el sello de un principal humano: certifica que el archivo lo publico llm.store, pero no aporta autoridad de persona. El vinculo con el sello humano queda como trabajo abierto (spec §7).
- El agente solo escribe propuestas sobre `workspace/README.md`; cualquier cambio efectivo requiere intervencion humana, lo que limita la automatizacion completa.
- Sin acceso a red y con un maximo de 6 rondas, el agente no puede consultar documentacion externa ni manejar proyectos grandes que exijan muchas iteraciones.
- Idioma declarado: solo ingles (`en`); no se garantiza calidad en castellano u otros idiomas.
- Riesgo de alucinacion: no evaluado en la informacion disponible; al generar documentacion a partir de archivos, puede describir contenido de forma incorrecta si la lectura es parcial.
- Sesgos conocidos: no documentados; dependen del modelo base LFM3 de LiquidAI.
- Restricciones de licencia: MIT cubre el paquete, la especificacion, el vocabulario y las herramientas, pero no los pesos del modelo base, sujetos a la LFM Open License v1.0; es necesario revisar esa licencia antes de uso comercial de los pesos.
- Repositorio marcado como privado en la model card: la descarga requiere sesion iniciada o `huggingface-cli`; con 0 descargas y 0 likes, no hay evidencia de uso en produccion.
- Fecha de creacion y actualizacion (diciembre de 2026) posterior a la mayoria de referencias publicas; conviene verificar la vigencia de los enlaces y del runtime antes de adoptarlo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/CommandPrompt/readme-writer.llm
- Archivo del paquete: https://huggingface.co/CommandPrompt/readme-writer.llm/resolve/main/readme-writer.llm
- Clave publica de release: https://huggingface.co/CommandPrompt/readme-writer.llm/resolve/main/llm1-release-2026-12-p256.pub
- Vocabulario llm/1: https://huggingface.co/CommandPrompt/readme-writer.llm/resolve/main/llm-context.jsonld
- Script de verificacion ae: https://huggingface.co/CommandPrompt/readme-writer.llm/resolve/main/ae_oms.py
- Licencia: https://huggingface.co/CommandPrompt/readme-writer.llm/blob/main/LICENSE
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B-GGUF
- Revision del modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B-GGUF/tree/cd0c74c575b5c416f3011b5b4c298077f26ca8c2
- Spec llm/1 (Space llm.store): https://huggingface.co/spaces/CommandPrompt/llm.store
- Runtime WebGPU: https://webml-community-lfm3-1-7b-webgpu-pi.static.hf.space/runtime/Lfm3ForCausalLM.js
- OpenSSF Model Signing (OMS): https://github.com/sigstore/model-transparency

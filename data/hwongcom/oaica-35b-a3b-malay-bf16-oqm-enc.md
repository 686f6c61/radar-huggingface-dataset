# hwongcom/oaica-35b-a3b-malay-bf16-oqm-enc

## Resumen

OAICA-35B-A3B Malay es un modelo de lenguaje de tipo Mixture of Experts (MoE) con 35.000 millones de parametros totales y 3.000 millones activos, orientado al idioma malayo y publicado por el usuario hwongcom dentro del ecosistema OAICA. Se distribuye en el formato propietario `.oqm` (un contenedor cifrado por extensiones) en precision completa bf16, y es la exportacion para el motor CUDA `oaica_server` del modelo `oaica/oaica-35b-a3b-malay` en formato `.pqm`.

El repositorio ocupa 69,4 GB y contiene un unico fichero cifrado de 69.376.084.960 bytes. El acceso al contenido requiere una clave de modelo (key id 9) liberada mediante un contrato de licencia desde `license.oaica.com`, ademas de la clave de codigo del motor (1001) para arrancar el binario sellado. El tokenizador no va embebido: hay que usar el tokenizador propio del modelo o el sidecar `.tok` de la misma familia.

Su relevancia es limitada fuera del ecosistema OAICA: no hay resultados publicados de benchmarks, no se declaran idiomas soportados en la metadata de Hugging Face y el formato cifrado impide su uso con los runners habituales (llama.cpp, vLLM, Ollama). La ficha documenta lo que se puede verificar a partir de la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer; detalles de capas no disponibles |
| Parametros totales | 35B (segun el nombre del modelo) |
| Parametros activos | 3B (segun el nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 (precision completa); no se ofrecen cuantizaciones de menor precision en este repo |
| Idiomas soportados | malayo (segun tags y model card); lista oficial de idiomas no disponible |
| Licencia | other (licencia propietaria gestionada por contrato en license.oaica.com) |
| Formato de pesos | `.oqm` cifrado (733 extents, tensores raw row-major, sin repack); exportado desde GGUF bf16 convertido de safetensors |

Datos adicionales del repositorio:

| Parametro | Valor |
|---|---|
| Tamano del repo | 69,4 GB |
| Fichero principal | `oaica-35b-a3b-malay-261216-bf16.enc.oqm` (69.376.084.960 B) |
| SHA-256 del fichero cifrado | `86fd8546712793a2f9df89e9fc2a8de8a403d27c67df36df2b650cddc1e1a7f7` |
| SHA-256 del plaintext | `5e90a212e17160b9d6328b370218cafc959e7fc0a1cd513cf62ab68b897f4844` |
| Tokenizador | no embebido; usar el del modelo o el sidecar `.tok` de la familia |
| Descargas / likes | 0 / 0 |
| Fecha de creacion | 2026-12-16 |

## Arquitectura y entrenamiento

La model card identifica el modelo como MoE con 35B de parametros totales y 3B activos, lo que implica que solo una fraccion de los expertos se activa por token. No se documentan el numero de capas, la dimension del modelo, el numero de expertos ni la estrategia de enrutamiento. Tampoco se especifican la longitud de contexto, el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF, DPO o ajuste por instrucciones.

El proceso de exportacion si esta descrito: se parte de los safetensors publicados en `oaica/oaica-35b-a3b-malay-bf16`, se convierten a GGUF en bf16 y se pasan por `oqm_export --raw-only`, generando 733 extents con tensores en orden row-major sin reempaquetado. El resultado se cifra por extensiones, de modo que el fichero `.oqm` no es directamente legible por herramientas estandar. El motor de inferencia previsto es `oaica_server` (CUDA), un binario sellado que necesita la clave de codigo 1001 para arrancar.

## Capacidades

- Generacion de texto en malayo, segun la orientacion declarada del modelo.
- Razonamiento y generacion de codigo: no hay evidencia publicada que lo confirme ni lo desmienta.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo se declara malayo; no hay lista de idiomas.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.
- Inferencia restringida al motor `oaica_server` con licencia activa; no hay integracion conocida con runners estandar.

## Casos de uso

- Procesamiento de documentos en malayo: el modelo esta etiquetado como "Malay flagship" y "general", por lo que el escenario natural es resumen, clasificacion y extraccion de informacion sobre texto en malayo. La viabilidad depende de obtener la licencia y desplegar `oaica_server`.
- Atencion al cliente en malayo: conversaciones multi-turno en un unico idioma, siempre que la longitud de contexto (no publicada) sea suficiente para el historial. Requiere verificar el contexto real antes de disenar el producto.
- Generacion asistida de contenido en malayo: redaccion de borradores, correos y textos corporativos con un modelo de 35B totales y 3B activos, que reduce el coste computacional por token frente a un denso de 35B.
- Despliegue en infraestructura con GPU de 80 GB: al necesitar aproximadamente 70 GB de VRAM en bf16, encaja en una A100 80GB o H100 80GB dedicada, con el modelo completo residente en memoria.
- Evaluacion comparativa interna: util como referencia de calidad en malayo frente a modelos multilingues generalistas, siempre que se pueda acceder al peso descifrado y ejecutar el motor propietario.
- Integracion en productos con requisito de licencia controlada: el esquema de licencia por contrato con clave de contenido y clave de motor permite distribucion controlada, aunque anade una dependencia externa critica en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 70 GB en bf16 para los 69,4 GB de pesos, segun la propia model card.
- GPU recomendadas: una GPU de 80 GB (A100 80GB, H100 80GB) para mantener los pesos en VRAM.
- Offload: la model card indica que se puede descargar a RAM de host en una cantidad equivalente (unos 70 GB), con la penalizacion de velocidad correspondiente.
- GPU de consumo: no es viable en tarjetas de 24-32 GB a velocidad utilizable, segun el autor.
- Opciones de despliegue: exclusivamente `oaica_server` (motor CUDA propietario) con licencia activa; no hay soporte documentado para vLLM, llama.cpp, Ollama o TGI con el formato `.oqm` cifrado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No hay datos de rendimiento del modelo que permitan una comparativa cuantitativa. A nivel estructural, se puede contrastar con alternativas MoE abiertas de tamano comparable:

| Modelo | Parametros totales / activos | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| OAICA-35B-A3B Malay | 35B / 3B | no disponible | other (contrato) | `.oqm` cifrado | requiere licencia y motor propietario |
| Qwen3-30B-A3B | 30B / 3B aprox. | no disponible en esta ficha | Apache 2.0 (segun familia Qwen) | safetensors, GGUF | abierta en Hugging Face |
| Mixtral 8x7B | 46,7B / 12,9B | 32K (segun documentacion publica) | Apache 2.0 | safetensors, GGUF | abierta en Hugging Face |

La comparativa es estructural: no se dispone de MMLU, HumanEval ni GSM8K del modelo OAICA para establecer diferencias de calidad. La diferencia practica mas relevante es el formato cifrado y la licencia contractual frente a pesos abiertos en safetensors/GGUF.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados. Al estar orientado a malayo, es previsible un sesgo hacia ese idioma y su contexto cultural, pero no hay evaluaciones publicadas.
- Riesgo de alucinacion: no cuantificado; no hay benchmarks ni evaluaciones de fidelidad.
- Limitaciones de contexto e idioma: la longitud de contexto no esta publicada y solo se declara malayo; el rendimiento en otros idiomas es desconocido.
- Restricciones de licencia: licencia "other" con contrato en `license.oaica.com`; el uso comercial exige verificar los terminos del contrato, y el acceso al contenido depende de una clave de modelo y de una clave de motor.
- Dependencia de un binario sellado (`oaica_server`): el despliegue en produccion queda ligado al proveedor y a la disponibilidad del servicio de licencias.
- Tokenizador no embebido: hay que obtenerlo por separado (tokenizador del modelo o sidecar `.tok` de la familia), lo que anade un paso de configuracion y un riesgo de desalineacion.
- Repositorio sin traccion: 0 descargas y 0 likes, sin pipeline declarado ni idiomas en la metadata de Hugging Face; la validacion externa es inexistente.
- Requisito de hardware elevado: 70 GB de VRAM o de RAM de host en bf16, sin cuantizaciones alternativas en este repositorio.
- Procedencia: el vendedor declarado es BizTransit Sdn Bhd (Kuala Lumpur, Malasia); conviene revisar la cadena de custodia del modelo y los datos de entrenamiento antes de un uso regulado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/hwongcom/oaica-35b-a3b-malay-bf16-oqm-enc
- Modelo origen citado en la model card: `oaica/oaica-35b-a3b-malay` (formato `.pqm`)
- Modelo safetensors citado en la model card: `oaica/oaica-35b-a3b-malay-bf16`
- Portal de licencias: https://license.oaica.com
- Contacto de soporte: oaica@oaica.com
- Paper, blog o demo: no disponible

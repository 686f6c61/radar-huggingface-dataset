# DewDgiP/NemoChonk-Nano-95B-A7B-Misalign-Showcase-Strata

## Resumen
NemoChonk-Nano-95B-A7B-Misalign-Showcase-Strata es un pack cuantizado en formato `.strata` preparado por el usuario DewDgiP a partir del modelo base NemoChonk-Nano-95B-A7B-Misalign-Showcase de su mismo perfil. Se trata de un modelo de lenguaje de arquitectura MoE (mixture of experts) con 95,2 mil millones de parámetros totales y 6,7 mil millones activos, derivado del linaje NemoChonk-Nano de Mistral y empaquetado para el motor Strata, un runtime alternativo fork de Strata-nemochonk-6gb.

El objetivo declarado del pack es ejecutar un MoE de 95 B en GPU de 6 GB de VRAM: los expertos calientes permanecen en VRAM y el resto se descargan bajo demanda desde RAM del sistema. El fichero distribuye una cuantización de calidad (`W1 MXFP4_R1D2` / `W2 MXFP4_W2_R1D2` con embeddings en BF16) que pesa 51,25 GB (47,73 GiB), acompañada de un tokenizador de ~11 MB.

El modelo es relevante para desarrolladores que evalúan despliegues de MoE de gran tamaño en hardware de consumo, siempre que asuman la dependencia estricta del runtime propietario indicado (no funciona con Strata estándar ni con llama.cpp). Su estado es el de una release no oficial con pruebas en curso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts), formato Strata-nemochonk |
| Parametros totales | 95,2 B |
| Parametros activos | 6,7 B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 (`W1 MXFP4_R1D2` / `W2 MXFP4_W2_R1D2`), embeddings en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Mistral 5 Ecosystem Open-Weight License (MIT modificada) |
| Formato de pesos | `.strata` (Quality), tokenizer-serve/ |

| Fichero | Tamano | Notas |
|---|---|---|
| `NemoChonk-Nano-95B-A7B-Showcase-Quality.strata` | 51,25 GB (47,73 GiB) | Cuantizacion Quality, SHA-256 `297a3da3a1d3da53a29faa8cba3fe2d9e034644e83d6025c644cef91c4bb9934` |
| `tokenizer-serve/` | ~11 MB | Requerido junto al pack `.strata` |

## Arquitectura y entrenamiento
El modelo base es un MoE de 95,2 B de parámetros totales con 6,7 B activos por token, de la familia NemoChonk-Nano. Esta versión es una cuantizacion de calidad (etiqueta `base_model:` con `base_model_relation: quantized`), no un reentrenamiento: conserva la estructura de expertos del original y reduce la precisión de los pesos a MXFP4 con embeddings en BF16.

El pack está diseñado para el runtime `Strata-nemochonk-6gb`, fork de `Niko1221/Strata` (licencia MIT), que implementa un esquema de memoria híbrido: expertos calientes en VRAM y expertos fríos en memoria del sistema, con el comando `ncx` y `python3 -m server`. No hay información proporcionada sobre datos de entrenamiento, número de tokens, composición del dataset ni técnicas de alineación (RLHF, DPO) del modelo base.

## Capacidades
- Generación de texto en inglés/otros idiomas (no especificado): la model card declara `pipeline_tag: text-generation` y el modelo es solo texto.
- MoE con 6,7 B de parámetros activos por token, lo que reduce el coste de inferencia respecto a un 95 B denso.
- Cuantización MXFP4 diseñada para ejecutar el modelo en GPU de 6 GB con offload de expertos a RAM.
- Capacidades de razonamiento, código o matemáticas: no disponible (la model card no documenta evaluaciones ni capacidades concretas).
- Tool calling / function calling: no disponible.
- Soporte de agentes y multi-step reasoning: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (thinking mode, visión, audio): no disponibles; el modelo es solo texto.

## Casos de uso
- **Experimentación con MoE de gran tamaño en GPU de consumo**: permite probar un modelo de 95,2 B en GPUs con 6 GB de VRAM usando el runtime `Strata-nemochonk-6gb`, lo que abre la evaluación de MoE grandes a equipos sin hardware de centro de datos.
- **Prototipado de texto con presupuesto de VRAM limitado**: adecuado para pruebas de generación de texto en entornos de desarrollo con una única GPU consumer, aceptando una tasa de throughput inferior por el intercambio de expertos entre VRAM y RAM.
- **Evaluación de motores alternativos a llama.cpp**: útil como banco de pruebas para comparar el runtime Strata (fork de Niko1221/Strata) frente a otros backends en un mismo modelo MoE.
- **Investigación reproducible sobre cuantización MXFP4**: el pack Quality con embeddings BF16 permite estudiar la degradación de calidad de la cuantización MXFP4 en un MoE de 95 B frente a los safetensors originales.
- **Generación de texto en local con datos sensibles**: al ejecutarse en una máquina local con GPU de 6 GB, encaja en entornos donde no es posible enviar prompts a una API externa.
- **Pruebas de servidor HTTP de texto**: el runtime expone `python3 -m server`, por lo que el pack puede integrarse como servicio de generación de texto en un entorno de pruebas controlado.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- **VRAM mínima:** 6 GB, según la model card y el nombre del runtime (`Strata-nemochonk-6gb`).
- **RAM del sistema:** el pack en disco ocupa 51,25 GB (47,73 GiB); los expertos no cacheados en VRAM se cargan en RAM, por lo que se recomienda una cantidad de RAM comparable al tamaño del pack.
- **Almacenamiento:** ~51,25 GB libres para el pack `.strata` más ~11 MB para el tokenizador.
- **GPU recomendadas:** no disponible. El diseño apunta a GPUs consumer de 6 GB VRAM (no se indican modelos concretos).
- **Opciones de despliegue:** solo `grigoriitropin/Strata-nemochonk-6gb` (`ncx` + `python3 -m server`). No compatible con Strata estándar ni con llama.cpp. vLLM, Ollama y TGI no están soportados según la documentación disponible.
- **Latencia y throughput estimados:** no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Formato | Licencia |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Misalign-Showcase-Strata | 95,2 B | 6,7 B | no disponible | `.strata` | Mistral 5 Ecosystem Open-Weight |
| NemoChonk-Nano-95B-A7B-Misalign-Showcase (base) | 95,2 B | 6,7 B | no disponible | safetensors | Mistral 5 Ecosystem Open-Weight |

No se dispone de datos de rendimiento comparado ni de otros modelos alternativos documentados en la información proporcionada.

## Limitaciones y advertencias
- **No es una release oficial de Mistral**: es una cuantizacion de terceros con el nombre de licencia Mistral 5 Ecosystem Open-Weight License; la model card lo indica expresamente.
- **Restricción de licencia para uso comercial**: las empresas que operen un negocio Model-as-a-Service o que superen 1.000 millones de dólares de ingresos en 12 meses requieren una licencia comercial separada de Mistral.
- **Dependencia de runtime propietario**: solo funciona con `grigoriitropin/Strata-nemochonk-6gb`; no es compatible con Strata estándar ni con llama.cpp, lo que limita la portabilidad.
- **Estado inestable**: la model card indica que las pruebas en vivo y la documentación completa están en curso.
- **Solo texto**: no soporta visión ni audio.
- **Riesgo de alucinación y sesgos**: no documentado en la información disponible; al ser un modelo derivado y cuantizado, el riesgo de degradación por cuantización no está evaluado.
- **Contexto e idiomas**: no se especifican longitud de contexto ni idiomas soportados, lo que dificulta evaluar su idoneidad para producción.
- **Rendimiento sin evaluar**: no hay benchmarks publicados; cualquier decisión de producción debe basarse en pruebas propias.

## Enlaces
- [Hugging Face: DewDgiP/NemoChonk-Nano-95B-A7B-Misalign-Showcase-Strata](https://huggingface.co/DewDgiP/NemoChonk-Nano-95B-A7B-Misalign-Showcase-Strata)
- [Modelo base en Hugging Face](https://huggingface.co/DewDgiP/NemoChonk-Nano-95B-A7B-Misalign-Showcase)
- [GitHub: grigoriitropin/misalign-nemochonk (método y perfil)](https://github.com/grigoriitropin/misalign-nemochonk)
- [GitHub: grigoriitropin/Strata-nemochonk-6gb (runtime requerido)](https://github.com/grigoriitropin/Strata-nemochonk-6gb)
- [GitHub: Niko1221/Strata (fork original, MIT)](https://github.com/Niko1221/Strata)

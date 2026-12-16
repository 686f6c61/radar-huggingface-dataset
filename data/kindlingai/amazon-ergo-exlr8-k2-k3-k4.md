# kindlingai/amazon-ergo-exlr8-k2-k3-k4

## Resumen

Amazon Ergo EXLR8 (identificador `kindlingai/amazon-ergo-exlr8-k2-k3-k4`) es una cuantizacion en formato EXLR8 del modelo base `Amazon-FMR/Ergo-bf16`, publicada por el usuario `kindlingai`. Se trata de un modelo de lenguaje de tipo Mixture-of-Experts (MoE) con 64 capas, disenado para generacion de texto y conversacion en ingles. El autor indica que la cuantizacion ha sido codificada de forma distribuida en la plataforma Campfire (`ergo-mul1`, 16.191 slots) por 20 contribuyentes de la comunidad.

El modelo emplea una arquitectura hibrida con atencion GQA de ventana deslizante RoPE combinada con capas globales NoPE, y capas MoE con 256 expertos enrutados (top-8 con routing sigmoide) mas un experto compartido por capa; la capa L0 es un MLP denso. El paquete incluye un drafter DFlash para decodificacion especulativa (tamano de bloque 8, 1,82 GB de pesos). El repositorio ocupa 1.650,2 GB e incluye pesos de expertos cuantizados por capas a anchos variables de 2, 2,5, 3 y 4 bits.

La relevancia de esta publicacion radica en que ofrece una version cuantizada de baja precision (media de 2,5 bits por peso en expertos enrutados) de un modelo MoE de gran escala, lo que reduce el coste de almacenamiento e inferencia respecto al checkpoint BF16 original. El autor menciona que testers externos afirman que supera a Amazon Bedrock en sus evaluaciones, aunque se trata de una afirmacion de terceros no verificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido MoE: atencion GQA con ventana deslizante RoPE + capas globales NoPE; 64 capas; L0 densa, L1-L63 MoE |
| Parametros totales | no disponible |
| Parametros activos | no disponible (top-8 de 256 expertos enrutados + 1 experto compartido por capa) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXLR8 (exlr8-2p5): expertos enrutados a 2 / 2,5 / 3 bits (`up`) y 2 / 2,5 / 3 / 4 bits (`down`), media 2,5 bpw; experto compartido K4; matrices densas seleccionadas en MXFP8 nativo; resto en BF16/F32 |
| Idiomas soportados | ingles (`en`) |
| Licencia | no disponible (remite a `LICENSE.md` del repositorio) |
| Formato de pesos | safetensors (EXLR8, manifest `exlr8-v4-manifest`, trellis `pmul1x-f16`) |

## Arquitectura y entrenamiento

Amazon Ergo (`ErgoForCausalLM`, `model_type: "ergo"`) es un modelo de 64 capas que combina atencion GQA con ventana deslizante RoPE en algunas capas y atencion global NoPE en otras. La capa L0 es un MLP denso; las capas L1 a L63 son capas MoE con 256 expertos enrutados mediante routing sigmoide top-8 y un experto compartido por capa. Cada experto tiene dos proyecciones (`up` y `down`) y carece de proyeccion `gate`. El feed-forward usa activacion ReLU² no gated.

La cuantizacion EXLR8 asigna anchos de bits variables por capa a los expertos enrutados: 2, 2,5 o 3 bits para `up` y 2, 2,5, 3 o 4 bits para `down`, con una media de 2,5 bits por peso en ambos casos. El experto compartido se mantiene en K4 para `up` y `down` en todas las capas. En la parte densa, 130 matrices (las proyecciones `attention.wqkv` y `attention.wo` de las 64 capas, mas `feed_forward.up` y `feed_forward.down` de L0) estan preempaquetadas en MXFP8 nativo de EXLR8; el resto de tensores y el vocabulario conservan BF16/F32 original. El paquete incluye un drafter DFlash para decodificacion especulativa con tamano de bloque 8 y 1,82 GB de pesos. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto en ingles y conversacion multi-turno (`pipeline_tag: text-generation`, tag `conversational`).
- Razonamiento y generacion de codigo: no disponible de forma explicita en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles segun el campo `language`.
- Decodificacion especulativa mediante el drafter DFlash incluido (block size 8).
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Generacion de texto en ingles en produccion: el modelo puede servir como motor de completado o chat en aplicaciones donde el ingles sea el idioma principal, aprovechando su formato cuantizado de 2,5 bpw para reducir huella de memoria frente al BF16 original.
- Despliegue en infraestructura con memoria limitada: al ocupar 319,27 GiB en pesos de expertos y 22,55 GiB en pesos densos, la cuantizacion EXLR8 permite cargar el modelo en nodos con menos VRAM que los requeridos por el checkpoint BF16.
- Decodificacion especulativa de baja latencia: el drafter DFlash incluido (1,82 GB, bloque 8) permite acelerar la generacion mediante verificacion especulativa en escenarios interactivos.
- Servicio de chat conversacional: el modelo soporta el pipeline de generacion de texto y conserva el chat template del modelo base, lo que facilita su integracion en APIs conversacionales.
- Experimentacion e investigacion en cuantizacion MoE: el formato EXLR8 con anchos variables por capa y preempaquetado MXFP8 de matrices densas sirve como caso de estudio para tecnicas de compresion de modelos MoE de gran escala.
- Evaluacion comparativa frente a Amazon Bedrock: el autor cita afirmaciones de terceros sobre ventajas en evaluaciones, por lo que el modelo puede usarse como punto de partida para replicar dichas comparativas en entornos propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; el repositorio ocupa 1.650,2 GB en disco, con 319,27 GiB en pesos de expertos y 22,55 GiB en pesos densos, mas 1,82 GB del drafter DFlash.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible; el volumen de pesos sugiere que no cabe en GPU de consumo individuales.
- Opciones de despliegue: la libreria indicada es `trellis`; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Amazon Ergo EXLR8 (este) | no disponible (MoE, 256 expertos enrutados top-8, 64 capas) | no disponible | sin benchmarks publicados | no disponible | Hugging Face, 1.735 descargas |
| Amazon-FMR/Ergo-bf16 (base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para establecer una comparativa cuantitativa con modelos alternativos de la misma categoria.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: no disponible; al ser una cuantizacion agresiva (2,5 bpw de media en expertos enrutados), es previsible cierta degradacion respecto al modelo BF16, aunque no se documenta medicion alguna.
- Limitaciones de contexto o idioma: el modelo solo declara soporte de ingles; la longitud de contexto no esta disponible.
- Restricciones de licencia para uso comercial: no disponible; la model card remite a `LICENSE.md`, por lo que debe revisarse antes de cualquier uso comercial.
- Caveats para produccion: la afirmacion de que el modelo supera a Amazon Bedrock en evaluaciones es una declaracion de terceros no verificada, segun el propio autor. El repositorio es muy grande (1.650,2 GB) y requiere infraestructura de almacenamiento y memoria considerable. Los pesos K2/K3/K4 `mul1` anteriores estan archivados en la rama `mul1-k2-k3-k4`, lo que puede generar confusion sobre que version descargar.

## Enlaces

- Hugging Face: https://huggingface.co/kindlingai/amazon-ergo-exlr8-k2-k3-k4
- Modelo base: https://huggingface.co/Amazon-FMR/Ergo-bf16
- Plataforma de codificacion Campfire: https://campfire.kindlingai.dev
- Revision del modelo base citada: `f47e685ec4b5095a0880e05cc514a4026859f9ed`
- Rama archivada `mul1-k2-k3-k4`: commit `3eaf127a11782aa0a40fca347628abb34a047d0a`

# hanzoai/zen7-35b-a3b-mlx-8bit

## Resumen

Zen 7 Base 35B-A3B · MLX 8-bit es un paquete de pesos cuantizados en 8 bits en formato MLX para Apple Silicon, distribuido por Hanzo AI (Hanzo AI, Inc., San Francisco) como edicion empresarial derivada del maestro canonico `zenlm/zen7-35b-a3b-mlx-8bit`. Se trata de un modelo de generacion de texto con arquitectura MoE hibrida de 40 capas, 256 expertos enrutados de los que se activan 8 por token, y una ventana de 1.048.576 posiciones segun su `config.json`.

El modelo esta etiquetado para cargas de trabajo de codigo agentico y soporte de MCP (Model Context Protocol), con foco en despliegue sobre chips de Apple mediante la libreria MLX. La release de empaquetado identificada es `v20261218-v2g-enso-v2-hardortho-a085`, que segun el registro de empaquetado actualiza 76 tensores cuantizados y 16 tensores BF16.

Es relevante ahora porque ofrece una via de ejecucion local en hardware Apple para un MoE de gran ventana, con licencia Apache-2.0, pero conviene tener presente que el autor declara explicitamente que no acompana ningun informe de benchmarks a estos pesos y que la certificacion de formato emparejado ("paired-format") permanece sin verificar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida (tag de configuracion: `qwen4_moe`), 40 capas, 8 de 256 expertos enrutados por token, `ple_layer_ids = [2]` |
| Parametros totales | No disponible (el recuento de parametros del repo figura como sin verificar; no debe inferirse del tamano del repo) |
| Parametros activos | No disponible (la nomenclatura "A3B" sugiere ~3B activos, pero no se confirma en la informacion disponible) |
| Longitud de contexto | 1.048.576 posiciones (limite configurado; el autor advierte que el limite por si solo no demuestra calidad de recuperacion en toda esa longitud) |
| Tipos de cuantizacion | 8 bits (MLX) mas tensores BF16; 76 tensores cuantizados y 16 BF16 actualizados en la release indicada |
| Idiomas soportados | Ingles (en), chino (zh) y multilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors en formato MLX, 12 shards (59.009.432.378 bytes) mas pesos de recurrencia (`extras/zen7_loop_weights.safetensors`, 24.549.787 bytes) |

## Arquitectura y entrenamiento

La configuracion describe un transformer MoE hibrido de 40 capas con 256 expertos enrutados y seleccion top-8 por token, junto con un mecanismo de recurrencia cuyos pesos se distribuyen en un archivo separado (`zen7_loop_weights.safetensors`). El indice de tensores mapea 2.271 nombres de tensor a 12 shards, con un total de 59.033.982.165 bytes repartidos en 13 archivos, incluidas las sumas de verificacion SHA256. La arquitectura se empaqueta bajo el identificador `qwen4_moe` y anade `ple_layer_ids = [2]`, un parametro de capa con embeddings posicionales/aprendidos cuya semantica exacta no se detalla en la informacion disponible.

No hay datos publicados sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO. Tampoco se documenta en esta ficha ningun metodo de decodificacion especulativa o atencion lineal. El unico dato procedimental verificable es el empaquetado: release `v20261218-v2g-enso-v2-hardortho-a085`, derivada por fine-tuning de `zenlm/zen7-35b-a3b-mlx-8bit`, con verificacion por `SHA256SUMS` y snapshots reproducibles mediante `--revision`.

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`, etiqueta `conversational`).
- Codigo agentico: el modelo se etiqueta explicitamente como `agentic-coding`.
- Soporte de MCP (Model Context Protocol), segun las etiquetas del repositorio.
- Multilingue, con cobertura declarada de ingles, chino y otros idiomas.
- Ventana nominal de 1.048.576 posiciones para entradas largas.
- Cuantizacion de 8 bits con pesos BF16 parciales, orientada a inferencia en Apple Silicon.
- No se declaran capacidades de vision, audio ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Asistentes de programacion locales en macOS: el paquete MLX 8-bit permite ejecutar el MoE en Apple Silicon sin depender de la nube, integrarlo en el IDE y aprovechar la ventana de 1M posiciones para indexar repositorios completos.
- Agentes con MCP: al estar etiquetado para MCP, encaja como cerebro de un agente que invoca servidores de herramientas locales (ficheros, terminal, bases de datos) en flujos multi-paso, siempre que se valide previamente la fiabilidad del tool calling, no documentada en la ficha.
- Procesamiento de documentos extensos en chino e ingles: contratos, informes tecnicos o expedientes de cientos de miles de tokens caben en la ventana nominal, aunque la calidad de recuperacion a esa longitud no esta respaldada por benchmarks.
- Despliegue en Hanzo Cloud y `api.hanzo.ai`: la edicion se declara derivada para estos entornos de produccion y para `hanzo-engine`, lo que la hace candidata a servir cargas internas con licencia Apache-2.0.
- Generacion y revision de codigo en pipelines de CI: con 8 bits y pesos safetensors en shards, se puede versionar el snapshot exacto (commit ID) y fijar la revision en el pipeline para reproducibilidad.
- Prototipado de investigacion en cuantizacion: el repositorio publica el registro de empaquetado con tensores cuantizados y BF16 actualizados, util para comparar fidelidad de cuantizacion MLX de 8 bits frente al maestro.
- Base para fine-tuning local: licencia Apache-2.0 y formatos abiertos permiten adaptar el modelo a dominios especificos en hardware Apple con memoria unificada amplia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica literalmente: "No benchmark report for this package accompanies the weights". Tampoco se han facilitado metricas de latencia o throughput.

## Requisitos de hardware

- Inferencia orientada a Apple Silicon exclusivamente: el formato es MLX, con la libreria `mlx` declarada como `library_name`, por lo que no es ejecutable directamente en GPU CUDA sin reconversion.
- VRAM/memoria estimada: no disponible. El autor advierte de forma explicita que no debe inferirse el tamano de pesos ni la VRAM a partir del recuento de parametros sin verificar; el repo ocupa 59,1 GB, pero esa cifra incluye 13 archivos y no equivale a memoria de inferencia.
- Memoria unificada: con arreglo al tamano del repositorio, los equipos con 64 GB o mas de memoria unificada son el escenario razonable, pero no hay confirmacion en la ficha del autor.
- GPU recomendadas: Apple M-series (M2/M3/M4 Max o Ultra) por la naturaleza MLX del paquete; no aplican A100, H100 ni RTX 4090 en su forma actual.
- Opciones de despliegue: MLX (`mlx`, `mlx-lm`) y `hanzo-engine` segun la model card. Integraciones con vLLM, llama.cpp, Ollama o TGI no estan declaradas en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| hanzoai/zen7-35b-a3b-mlx-8bit | MoE hibrida, 40 capas, top-8 de 256, MLX 8-bit | 1.048.576 posiciones | Apache-2.0 | Hugging Face | 0 descargas, 0 likes en la informacion disponible |
| zenlm/zen7-35b-a3b-mlx-8bit | Maestro canonico del que deriva | No disponible | Apache-2.0 | Hugging Face | Base declarada del fine-tune |
| Alternativas de otros MoE de ~30B | No disponible | No disponible | No disponible | No disponible | No se han facilitado comparables en la informacion disponible |

## Limitaciones y advertencias

- Ausencia de benchmarks: no existe informe de rendimiento para este paquete, por lo que cualquier evaluacion comparativa debe medirse internamente.
- Certificacion de formato emparejado sin verificar: la model card indica "Paired-format certification remains unverified", lo que afecta a la garantia de equivalencia con el maestro.
- Recuento de parametros sin verificar: el propio repositorio advierte de que el recuento de parametros no esta verificado; no debe asumirse un tamano de pesos o de memoria a partir de la etiqueta "35B-A3B".
- Contexto largo no equivalente a calidad: el autor advierte que el limite de 1.048.576 posiciones no demuestra calidad de recuperacion a esa longitud.
- Idiomas: cobertura declarada orientada a ingles y chino ("multilingual" sin detalle). No se documenta ni evalua el espanol.
- Riesgo de alucinacion: sin datos de evaluacion de fidelidad; debe asumirse el riesgo habitual en modelos generativos y aplicar validacion en produccion.
- Sesgos: no disponibles; no se detalla la composicion del dataset de entrenamiento.
- Licencia Apache-2.0: permisiva para uso comercial, pero remite a `NOTICE` para atribuciones del autor.
- Riesgo de integracion: el paquete es exclusivo de Apple Silicon via MLX; llevar a CUDA o servidores x86 requiere conversion o buscar el formato alternativo no verificado.
- Adopcion incipiente: 0 descargas y 0 likes en el momento de los datos, sin comunidad que haya reportado incidencias.
- Dependencia de dos ficheros de pesos: los pesos de recurrencia viven en `extras/zen7_loop_weights.safetensors`; hay que descargar el repositorio completo y validar `SHA256SUMS` para evitar inferencias corruptas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hanzoai/zen7-35b-a3b-mlx-8bit
- Maestro canonico: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-8bit
- Configuracion: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-8bit/raw/main/config.json
- Indice de tensores: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-8bit/raw/main/model.safetensors.index.json
- Sumas de verificacion: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-8bit/raw/main/SHA256SUMS
- Licencia: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-8bit/raw/main/LICENSE
- Atribuciones: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-8bit/raw/main/NOTICE
- Hanzo AI: https://hanzo.ai
- Zen LM: https://zenlm.io
- Zoo Labs Foundation: https://zoo.ngo

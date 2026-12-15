# neelvarma/dinov2-saes

## Resumen

`neelvarma/dinov2-saes` es una coleccion de 15 autoencoders dispersos (SAE) de tipo TopK entrenados sobre activaciones del modelo de vision DINOv2 de Meta, concretamente sobre la variante `facebook/dinov2-with-registers-base` y variantes relacionadas. No es un modelo generativo: es un artefacto de investigacion para interpretabilidad mecanicista que permite descomponer las activaciones del transformer de vision en caracteristicas dispersas y analizables. Lo publica el autor `neelvarma` como material complementario del articulo *Decoding the Functional Roles of Register and High Norm Patch Tokens in Vision Transformers*.

El repositorio incluye los pesos de los SAE, sus configuraciones de entrenamiento, metadatos de frecuencias de latentes, un manifiesto (`checkpoint_manifest.json`) y un cargador de inferencia propio basado en `dictionary_learning`. El tamano total del repositorio es de aproximadamente 0,4 GB. Su relevancia actual radica en que los SAE sobre modelos de vision son una linea de trabajo emergente para entender que representan los tokens de registro y los tokens de parche de norma alta en ViT, un fenomeno poco estudiado en comparacion con los SAE sobre modelos de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Autoencoder disperso TopK (SAE) sobre activaciones residuales de DINOv2 (ViT) |
| Parametros totales | No disponible (depende del checkpoint; dimensiones y esparsidad en `checkpoint_manifest.json`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (no es un modelo de lenguaje; opera sobre activaciones de parches de imagen) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo de vision) |
| Licencia | CC BY 4.0 para pesos y material de investigacion; MIT para el codigo del cargador incluido |
| Formato de pesos | State dictionaries de PyTorch (`ae.pt`) con cargador propio `AutoEncoderTopK` |

## Arquitectura y entrenamiento

Cada checkpoint es un autoencoder disperso TopK que se entrena para reconstruir activaciones de la corriente residual de una capa concreta de DINOv2 (por ejemplo, `enc_res_out_layer_8`) manteniendo activas solo las k caracteristicas mas relevantes. Los nombres de checkpoint codifican la variante de DINOv2, la capa, la dimension del diccionario, el valor de k y la esparsidad (por ejemplo, `top_k_2048_6_1` o `top_k_128_6_0.05`). El entrenamiento se realiza con el framework `dictionary_learning`, que expone `AutoEncoderTopK`.

Un punto tecnico importante documentado por el autor: los checkpoints etiquetados como `registers_only` se entrenaron con un selector historico que tomaba las cuatro posiciones finales de la secuencia `[257:261)`, mientras que DINOv2-with-registers coloca los tokens de registro reales en `[1:5)`. Por tanto, esos checkpoints no son SAE de solo-registros en sentido estricto, sino de posiciones terminales de parche; el autor conserva los nombres y el comportamiento historicos por trazabilidad. Los SAE usados en los analisis correctivos tienen configuraciones de entrenamiento sobre todos los tokens.

## Capacidades

- Descomposicion de activaciones de DINOv2 en caracteristicas dispersas interpretables (diccionarios TopK).
- Analisis de la funcion de tokens de registro y de tokens de parche de norma alta en ViT.
- Extraccion de frecuencias de latentes y metadatos de evaluacion asociados a cada checkpoint.
- Carga mediante el cargador incluido `AutoEncoderTopK.from_pretrained` (no usa la interfaz `AutoModel` de Transformers).
- Codificacion exacta top-k por defecto; la codificacion basada en umbral no esta soportada en los checkpoints con buffer de umbral no finito.
- Verificacion de integridad mediante `SHA256SUMS` y archivos de release con checksums fijados.
- No dispone de generacion de texto, tool calling, capacidades de agente ni multilingues por su naturaleza de artefacto de interpretabilidad.

## Casos de uso

- Interpretabilidad de ViT en investigacion: cargar un SAE de una capa concreta de DINOv2 y analizar que caracteristicas se activan ante imagenes de ImageNet, para estudiar la funcion de los tokens de registro. Es adecuado porque los SAE estan entrenados especificamente sobre esas activaciones residuales.
- Auditoria de tokens de registro y de parche de norma alta: usar los checkpoints con configuracion all-token para comparar la contribucion de cada tipo de token y validar hipotesis del articulo asociado.
- Reproduccion de resultados del paper: descargar `release-assets/` con los archivos de checksum fijado y ejecutar `sha256sum -c SHA256SUMS` para verificar los 15 checkpoints y el archivo de resultados crudos.
- Analisis de frecuencias de latentes: explotar los metadatos de frecuencia para identificar caracteristicas raras o dominantes y filtrar diccionarios antes de estudios posteriores.
- Deteccion de artefactos de entrenamiento: el smoke test con entrada cero y codificacion top-k exacta permite descartar checkpoints con parametros no finitos (se documenta un caso concreto no apto para inferencia).
- Base para nuevos SAE sobre vision: reutilizar las configuraciones de entrenamiento y el cargador como plantilla para entrenar SAE sobre otras capas o variantes de DINOv2.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que el smoke test de validacion no establece la reproduccion de las metricas reportadas en el articulo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio completo ocupa 0,4 GB, por lo que los checkpoints individuales son pequenos y caben en CPU o en cualquier GPU consumer.
- GPU recomendadas: no se especifican; el ejemplo de carga del autor usa `device="cpu"`.
- Cabe en GPU consumer: si, con alta probabilidad, dado el tamano reducido de los state dictionaries; no se da una cifra de VRAM concreta.
- Opciones de despliegue: cargador propio `AutoEncoderTopK` del paquete `dictionary_learning` incluido en el repositorio; no se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI (no aplica a este tipo de artefacto).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Licencia | Disponibilidad |
|---|---|---|---|---|
| `neelvarma/dinov2-saes` | Coleccion de 15 SAE TopK sobre DINOv2 | DINOv2-with-registers (ViT) | CC BY 4.0 (pesos) / MIT (codigo) | Hugging Face, 0 descargas, 1 like |
| SAE de interpretabilidad sobre LLM (por ejemplo, familias tipo Gemma Scope o SAE de Anthropic) | SAE sobre modelos de lenguaje | LLM transformer | Variable | Publicos, pero sobre texto, no vision |
| SAE sobre CLIP / ViT sin registros | SAE sobre vision | CLIP o DINOv2 sin registers | Variable | No disponible en la informacion proporcionada |

No se dispone de datos suficientes en la informacion proporcionada para una comparativa numerica de rendimiento con alternativas concretas.

## Limitaciones y advertencias

- Un checkpoint (`saes/facebook_dinov2-with-registers-small/enc_res_out_layer_8_top_k_128_6_0.05_33958568_registers_only/trainer_0/ae.pt`) contiene parametros no finitos y no es apto para inferencia; se conserva solo por trazabilidad.
- Los checkpoints `registers_only` no corresponden a tokens de registro reales: el selector historico tomaba `[257:261)` en lugar de `[1:5)`. Interpretarlos como SAE de solo-registros induce a error.
- La codificacion basada en umbral no esta soportada en checkpoints con buffer de umbral no finito; debe usarse la codificacion top-k exacta por defecto.
- El smoke test de validacion no garantiza la reproduccion de las metricas del articulo.
- Los pesos base de DINOv2 y las muestras de ImageNet se obtienen por separado para la reproduccion.
- El cargador no usa la interfaz `AutoModel` de Transformers; requiere el codigo incluido en el repositorio.
- Riesgo de alucinacion y sesgos: no aplica en el sentido habitual de un modelo generativo, pero los SAE heredan los sesgos de las representaciones de DINOv2 subyacentes.
- Restricciones de licencia: los pesos y material de investigacion son CC BY 4.0 (requieren atribucion); el codigo del cargador es MIT. Revisar `LICENSE`, `LICENSE-PAPER-DATA.md`, `NOTICE.md` y `LICENSES/` para terminos de terceros.
- Repositorio con 0 descargas y 1 like: ecosistema minimo, sin garantia de mantenimiento ni soporte.

## Enlaces

- Hugging Face: https://huggingface.co/neelvarma/dinov2-saes
- Repositorio fuente del articulo: https://github.com/NVarma77/decoding-register-patch-transformers
- Modelo base DINOv2-with-registers: https://huggingface.co/facebook/dinov2-with-registers-base

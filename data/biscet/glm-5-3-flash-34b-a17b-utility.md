# biscet/GLM-5.3-Flash-34B-A17B-Utility

## Resumen

GLM-5.3-Flash-34B-A17B-Utility es un paquete de pesos auxiliares, parches y herramientas publicado por Egor Prokhorov (biscet) para reproducir y auditar la construccion del modelo GLM-5.3-Flash-34B-A17B, un derivado podado y fusionado de la familia GLM-5.3-Flash de zai-org. No es un modelo listo para inferencia directa: contiene las matrices BF16 del experto compartido (Shared AZ), los pares LoRA seleccionados del ajuste Geo3K, el parche RCO 1.0 y el mapa de expertos retenidos, todo ello empaquetado junto a scripts en Python que reconstruyen el GGUF final byte a byte.

El modelo subyacente emplea una arquitectura de mezcla de expertos (MoE) con 34.240 millones de parametros totales y aproximadamente 17.330 millones activos mediante enrutamiento top-8. La construccion parte de un proceso REAP de poda de expertos: se retienen 24 de los 288 expertos enrutados en cada una de las 42 capas MoE, usando estadisticas de saliencia publicadas. Sobre esa base se aplican tres etapas de fusion: las matrices del experto compartido, los factores LoRA de Geo3K (rango 16, alpha 32) y el parche RCO 1.0 derivado de la diferencia FP32 entre dos revisiones Q4_K_M.

La relevancia de este repositorio es de caracter metodologico: permite reproducir una release cuantizada Q5_K_M desde cero, recuperar estados intermedios de la fusion y aislar el cambio numerico de cualquier tensor individual. Esta pensado para investigadores que necesitan verificar la trazabilidad de un merge complejo sobre un MoE, no para usuarios que quieran desplegar el modelo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GLM-5.3-Flash text backbone, `glm5-next`, mezcla de expertos (MoE) |
| Parametros totales | 34.240 millones |
| Parametros activos | Aproximadamente 17.330 millones (enrutamiento top-8) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q5_K_M (release), Q4_K_M (donantes RCO), BF16 (matrices y factores), FP32 (diferencia RCO) |
| Idiomas soportados | Ruso (ru), ingles (en) |
| Licencia | MIT |
| Formato de pesos | GGUF, Safetensors (componentes BF16), parches XOR con zlib |

## Arquitectura y entrenamiento

El backbone es un transformer con mezcla de expertos de la familia GLM-5.3-Flash (`glm5-next`), con 42 capas MoE. Cada capa contiene 288 expertos enrutados originales, de los cuales el proceso REAP retiene 24 segun estadisticas de saliencia publicadas en el repositorio `patrickbdevaney/GLM-5.3-Flash-prune-vs-quant-matched-bytes`. El router selecciona 8 expertos por token en cada capa, lo que da lugar a los aproximadamente 17.330 millones de parametros activos sobre un total de 34.240 millones.

El entrenamiento del modelo base no esta documentado en la informacion disponible. La construccion de este paquete si esta detallada: la secuencia de fusion es Q5 podado, despues Shared AZ con alpha igual a 1, despues Geo3K con c igual a 1, despues RCO con c igual a 1 y finalmente la cabecera de release. Los componentes incluyen 126 matrices BF16 completas del experto compartido (proyecciones gate, up y down en cada capa MoE), 3.595 pares LoRA A/B de rango 16 y alpha 32 que cubren atencion, MLPs densos, expertos compartidos, expertos enrutados retenidos y routers, y un parche RCO derivado de la diferencia FP32 entre dos revisiones Q4_K_M desquantizadas. La innovacion tecnica principal es la reproducibilidad byte a byte mediante parches XOR reversibles y verificacion de digests SHA-256 por etapa.

## Capacidades

- El paquete no ejecuta inferencia por si mismo: su funcion es reconstruir y auditar el GGUF del modelo principal GLM-5.3-Flash-34B-A17B.
- Reconstruccion byte a byte del GGUF de release Q5_K_M desde la base podada, con verificacion de SHA-256 en cada etapa.
- Recuperacion de estados intermedios de la fusion (por ejemplo, el build AZ + Geo3K previo al RCO) para comparar respuestas antes y despues de cada etapa.
- Extraccion del cambio numerico de un tensor individual mediante los parches XOR y los rangos de bytes de origen.
- Aplicacion selectiva de componentes: matrices Shared AZ, factores LoRA Geo3K o parche RCO de forma independiente.
- Mapeo de expertos que traduce el ID original de cada experto a su slot en el modelo podado.
- Descarga granular por componente mediante la CLI de Hugging Face.
- Idiomas del modelo subyacente: ruso e ingles.

## Casos de uso

- Reproduccion de una release cuantizada: un investigador descarga el paquete completo y ejecuta `tools/apply.py` desde la etapa `base` hasta `release` para obtener un GGUF identico al publicado, verificando cada digest SHA-256 intermedio.
- Auditoria de un merge MoE: permite inspeccionar como afecta cada etapa (Shared AZ, Geo3K, RCO) a los pesos finales, aislando el efecto de cada componente sobre tensores concretos.
- Depuracion de diferencias de comportamiento: recuperando el build intermedio AZ + Geo3K se pueden comparar respuestas antes y despues del merge RCO para atribuir cambios de calidad a una etapa concreta.
- Investigacion sobre poda de expertos: el mapa de expertos y las estadisticas de saliencia permiten estudiar el impacto de retener 24 de 288 expertos por capa en un MoE de 34.000 millones de parametros.
- Reutilizacion de componentes en otros experimentos: las matrices BF16 del experto compartido y los factores LoRA de rango 16 pueden aplicarse a variantes del modelo base para probar hipotesis de fusion.
- Verificacion de integridad en cadena de suministro: los parches XOR reversibles y los indices de parche permiten comprobar que un GGUF distribuido coincide exactamente con el proceso de construccion declarado.
- Formacion y docencia: el paquete sirve como ejemplo documentado de receta de merge reproducible en formato JSON, util para ensenar tecnicas de weight delta y LoRA merge.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El paquete de utilidades ocupa aproximadamente 5,00 GiB y se reconstruye con la biblioteca estandar de Python 3.9 o superior en CPU, sin GPU.
- La reconstruccion del GGUF de release requiere unos 23,36 GiB de espacio libre en disco para el fichero de salida.
- Para ejecutar el modelo principal GLM-5.3-Flash-34B-A17B (no este paquete) se necesita hardware capaz de servir un MoE de 34.240 millones de parametros totales; la VRAM concreta no esta disponible en la informacion proporcionada.
- Opciones de despliegue del modelo principal: llama.cpp (formato GGUF, tag `llama-cpp`); otras opciones como vLLM, Ollama o TGI no estan confirmadas en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| GLM-5.3-Flash-34B-A17B-Utility (este paquete) | 34.240 M | ~17.330 M | no disponible | MIT | GGUF, Safetensors |
| GLM-5.3-Flash-34B-A17B (modelo principal) | 34.240 M | ~17.330 M | no disponible | MIT | GGUF |
| zai-org/GLM-5.3-Flash (base) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Este repositorio no es un modelo ejecutable: para inferencia hay que descargar el GGUF del repositorio principal `biscet/GLM-5.3-Flash-34B-A17B`.
- El paquete esta marcado como experimental y de utilidades; no hay garantias de estabilidad de la receta de merge.
- La licencia MIT del paquete no implica necesariamente los mismos terminos para el modelo base zai-org/GLM-5.3-Flash; conviene verificar la licencia del modelo original antes de uso comercial.
- Solo se declaran los idiomas ruso e ingles; el rendimiento en castellano no esta documentado.
- El proceso REAP retiene 24 de 288 expertos por capa, lo que puede degradar capacidades respecto al modelo sin podar; no se han publicado benchmarks que lo cuantifiquen.
- La reconstruccion exige coincidencia exacta de digests SHA-256; cualquier GGUF modificado o recuantizado no sera compatible con las etapas declaradas.
- Riesgo de alusionacion y sesgos del modelo subyacente: no documentado en la informacion disponible.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion comunitaria.

## Enlaces

- Repositorio del paquete: https://huggingface.co/biscet/GLM-5.3-Flash-34B-A17B-Utility
- Modelo principal: https://huggingface.co/biscet/GLM-5.3-Flash-34B-A17B
- Modelo base: https://huggingface.co/zai-org/GLM-5.3-Flash
- Donante AZ: https://huggingface.co/azampatti/GLM-5.3-Flash-AZ
- Donante Geo3K: https://huggingface.co/HollowMan6/GLM-5.3-Flash-Geo3K-RL-LoRA-step20
- Donante RCO: https://huggingface.co/lapadatbogdan/GLM-5.3-Flash-Coder-RCO-152E-GGUF
- Estadisticas de saliencia y mascaras REAP: https://huggingface.co/patrickbdevaney/GLM-5.3-Flash-prune-vs-quant-matched-bytes#expert-saliency-and-masks-v4-calibration-pass
- Perfil del autor: https://huggingface.co/biscet

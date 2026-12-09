# joshuaswarren/tfq3-tfpn-control

## Resumen

`joshuaswarren/tfq3-tfpn-control` no es un modelo de lenguaje entrenado, sino un checkpoint de control de formato publicado para la revisión de un pull request del proyecto `ashhart/TensorFold`. Contiene dos directorios de shards (`v3` y `v4`) que reproducen el layout binario TFPN (TensorFold Quantized Packet Network) empleado por los lectores de shards densos de TFQ3. Su proposito es servir como fixture reproducible para las pruebas de limites de cabecera y metadatos de tensor en los motores `engines/vulkan_tf` (TFPN v4) y `engines/mlx_tf` (TFPN v3).

El contenido de los shards es un patron determinista generado por los escritores de produccion del repositorio (`writeTfpnShard` y `writeTfpnV4Shard`); no hay pesos entrenados ni numerica significativa. Cada shard incluye `pw_v3_tables.bin`, un codebook de 16384 bytes identico al publicado en `aakaashj/Inkling-2-Small-TFQ3-4bit`. El repositorio ocupa 0.0 GB y acumula 28 descargas.

Es relevante unicamente para desarrolladores que trabajen en el formato TFPN o en los motores Vulkan/MLX de TensorFold: permite validar el parseo de cabeceras, offsets y regiones de escalas/sesgos sin depender de un modelo real. No debe confundirse con un modelo generativo utilizable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo neuronal; es un checkpoint de control de formato binario) |
| Parametros totales | no disponible (los shards contienen 5 tensores sinteticos de patron determinista) |
| Parametros activos | no aplica |
| Longitud de contexto | no aplica |
| Tipos de cuantizacion | TFQ3 mixed-rate (3/4/5 bits) con `flag_fwht128` en cada meta |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | `.tffpw` (shards TFPN v3 y v4) mas `pw_v3_tables.bin` |

## Arquitectura y entrenamiento

No hay arquitectura de red neuronal ni proceso de entrenamiento. El repositorio contiene dos shards binarios que materializan el layout TFPN: la version v3 usa regiones solo de escalas, campos de cabecera `pad0`/`pad1`, dimensiones multiplo de 128 (`%128`) y `(R/128)*(C/128)` mitades de escala; la version v4 usa `block_size=32`, regiones `off_biases` con escalas y sesgos, dimensiones `C%32`, `R*(C/32)` mitades de escala y el flag `flag_fwht128`.

Los bytes se emiten con los escritores de produccion del repositorio y el contenido es un patron determinista. El proposito declarado es ejercitar los limites de cabecera y metadatos (`off_meta`, `off_scales`, `off_biases`, `off_weights`, `total_scale_halfs`, `total_weight_words`), no la numerica. Los cinco tensores comparten la misma configuracion en ambos shards: `q_proj` (256x512, 4 bits), `gate_proj` (512x256, 3 bits), `up_proj` (512x256, 3 bits), `down_proj` (256x512, 5 bits) y `lm_head` (1024x512, 4 bits).

## Capacidades

- No genera texto, no razona, no ejecuta codigo ni procesa vision: es un fixture binario.
- Sirve como caso de prueba reproducible para los lectores TFPN v3 y v4 de TensorFold.
- Permite validar el parseo de cabeceras, offsets por tensor (`sc_off`, `word_off`, `word_count`) y regiones de escalas/sesgos.
- Incluye el codebook `pw_v3_tables.bin` de 16384 bytes para pruebas de decodificacion.
- No soporta tool calling, agentes, multilingue ni modos de pensamiento.
- Util como referencia de layout para implementaciones alternativas del formato TFPN.

## Casos de uso

- Pruebas de regresion en `engines/vulkan_tf`: cargar `v4/model_tfq3-00001.tffpw` (655360 bytes) y verificar que los offsets `off_meta=64`, `off_scales=16384`, `off_biases=81920`, `off_weights=147456` se leen correctamente.
- Pruebas de regresion en `engines/mlx_tf`: cargar `v3/model_tfq3-00001.tffpw` (540672 bytes) y comprobar `total_scale_halfs=64` y `total_weight_words=126976`.
- Validacion de limites de cabecera: usar los campos `pad0`/`pad1` de v3 y `off_biases` de v4 para detectar lecturas fuera de rango.
- Verificacion de offsets por tensor: comprobar los pares `sc_off`/`word_off`/`word_count` de cada tensor (por ejemplo, `lm_head` con `16384/61440/65536`).
- Integracion en CI del repositorio TensorFold: ejecutar los tests de bounds contra estos shards fijos en cada PR.
- Desarrollo de escritores alternativos: comparar la salida de `writeTfpnShard`/`writeTfpnV4Shard` byte a byte contra estos shards de referencia.
- Pruebas del codebook: validar la carga de `pw_v3_tables.bin` en decodificadores TFQ3.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica; los shards ocupan menos de 1 MB en disco (655360 y 540672 bytes).
- GPU: cualquiera compatible con los motores Vulkan o MLX; no requiere acelerador dedicado.
- Cabe en cualquier equipo, incluidos portatiles sin GPU dedicada.
- Despliegue: mediante los motores `engines/vulkan_tf` y `engines/mlx_tf` de TensorFold; no es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no aplica (no hay inferencia).

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Proposito | Licencia |
|---|---|---|---|---|
| `joshuaswarren/tfq3-tfpn-control` | Fixture de formato TFPN | <1 MB | Pruebas de bounds de lectores TFPN v3/v4 | apache-2.0 |
| `aakaashj/Inkling-2-Small-TFQ3-4bit` | Modelo cuantizado TFQ3 | no disponible | Inferencia real en formato TFQ3 | no disponible |
| `ashhart/TensorFold` | Repositorio de motores | no aplica | Implementacion de referencia de TensorFold | no disponible |

No se dispone de modelos comparables adicionales en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no puede usarse para generacion, razonamiento ni ninguna tarea de IA.
- El contenido de los shards es un patron determinista; no contiene pesos reales ni informacion semantica.
- Solo es valido para pruebas de formato; los resultados de numerica no son representativos.
- La licencia apache-2.0 permite uso comercial, pero el valor practico fuera del desarrollo de TensorFold es nulo.
- Depende de la version de los motores `vulkan_tf` y `mlx_tf`; cambios de layout pueden invalidar los offsets publicados.
- No hay informacion sobre sesgos, alucinacion ni idiomas porque no aplica.
- El repositorio tiene 0 likes y 28 descargas; no hay garantia de mantenimiento futuro.

## Enlaces

- Hugging Face: https://huggingface.co/joshuaswarren/tfq3-tfpn-control
- Repositorio TensorFold: https://github.com/ashhart/TensorFold (referenciado en la model card)
- Modelo de referencia del codebook: https://huggingface.co/aakaashj/Inkling-2-Small-TFQ3-4bit (referenciado en la model card)

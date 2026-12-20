# baker76/textserver-models

## Resumen

`baker76/textserver-models` no es un modelo completo, sino un repositorio de parches de pesos destinado a la herramienta `textserver` de Baker76, un fork de Nibbler (Helge Keck, licencia MIT). El repositorio contiene un unico fichero, `uncensored-heretic-v3/heretic-v3-44.safetensors` (415.242.280 bytes, unos 0,4 GB), con 44 tensores en BF16 que corresponden a las proyecciones de salida de atencion y atencion lineal, y a las proyecciones down del experto compartido, en las capas 18 a 39 del modelo base.

Estos tensores son exactamente los que el modelo `OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v3` modifico respecto a `Qwen/Qwen4-35B-A3B`, generado con la herramienta Heretic de p-e-w. La utilidad practica es aplicar un ajuste de desalineacion ("uncensoring") sobre los pesos de `nvidia/Qwen4-35B-A3B-NVFP4` al arrancar `textserver` con la opcion `--uncensored`, sin necesidad de descargar un checkpoint completo. La relevancia es acotada: se trata de un artefacto tecnico de distribucion de parches, no de un modelo entrenado de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Parche de pesos sobre un transformer MoE (Qwen4-35B-A3B); el repositorio no define arquitectura propia |
| Parametros totales | No disponible (el repo contiene 44 tensores en BF16, 415.242.280 bytes; no es un modelo completo) |
| Parametros activos | No disponible (el modelo base se denomina 35B-A3B, pero no se confirma en la informacion) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 en los tensores del parche; el modelo base de destino se carga en NVFP4 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16) + `manifest.json` con origen y SHA-256 de cada tensor |

## Arquitectura y entrenamiento

El repositorio no entrena ningun modelo. Su contenido es un subconjunto de tensores extraidos de la revision `f007c8c8a042a62c4e42eeb95e9003f3b560696e` de `OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v3`, que a su vez deriva de `Qwen/Qwen4-35B-A3B`. Los 44 tensores afectados son las proyecciones de salida de los modulos de atencion y de atencion lineal, mas las proyecciones down del experto compartido, concentrados en las capas 18 a 39.

El proceso de modificacion se realizo con Heretic (p-e-w), una herramienta de ablacion de direcciones de rechazo en modelos alineados. El fichero `manifest.json` documenta el fichero de origen y el SHA-256 de cada tensor, lo que permite verificar la integridad de la aplicacion del parche. `textserver` superpone estos tensores sobre los homonimos de `nvidia/Qwen4-35B-A3B-NVFP4` cuando se inicia con `--uncensored`; la opcion esta desactivada por defecto.

## Capacidades

- Aplicacion selectiva de un parche de pesos sobre un modelo Qwen4-35B-A3B cuantizado en NVFP4, sin reemplazar el checkpoint completo.
- Verificacion de integridad por tensor mediante SHA-256 en `manifest.json`.
- Reduccion sustancial de la alineacion de seguridad del modelo base, segun la propia model card del modelo de origen.
- Capacidades heredadas del modelo base (generacion de texto, razonamiento, codigo, tool calling, multilingue): no disponibles en detalle en la informacion proporcionada.
- No se documentan capacidades de vision, audio, modo thinking ni soporte de agentes para este artefacto.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el parche permite comparar el comportamiento de un mismo modelo Qwen4-35B-A3B con y sin los 44 tensores modificados, aislando el efecto de las capas 18-39 en la tasa de rechazos.
- Evaluacion de tecnicas de ablacion: al estar limitado a proyecciones de salida de atencion y al experto compartido, sirve para estudiar que subconjunto de pesos concentra la alineacion de seguridad.
- Distribucion eficiente de variantes: un fichero de 0,4 GB frente a un checkpoint completo de decenas de GB facilita publicar y versionar ajustes concretos.
- Pruebas de robustez de filtros de contenido: util para validar si un sistema de moderacion externo detecta respuestas generadas por un modelo con alineacion reducida.
- Integracion en pipelines de evaluacion de `textserver`: permite activar y desactivar la variante con `--uncensored` para pruebas A/B reproducibles.
- Auditoria de procedencia de pesos: el `manifest.json` con SHA-256 por tensor permite trazar el origen exacto de cada modificacion en un entorno de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El parche en si ocupa 0,4 GB en disco; no requiere VRAM adicional por si mismo, pero se superpone a un modelo base Qwen4-35B-A3B.
- La VRAM necesaria viene determinada por el modelo base en NVFP4 (`nvidia/Qwen4-35B-A3B-NVFP4`); no se proporciona una cifra concreta en la informacion disponible.
- GPU recomendadas: no disponibles; el modelo de destino usa NVFP4, formato orientado a GPU NVIDIA con soporte de precisiones de 4 bits.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: `textserver` (fork de Nibbler) con la opcion `--uncensored`; no se documentan vLLM, llama.cpp, Ollama ni TGI para este artefacto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| `baker76/textserver-models` | Parche de pesos (44 tensores BF16) | No aplica (0,4 GB) | No disponible | Apache-2.0 | Se superpone a `nvidia/Qwen4-35B-A3B-NVFP4` |
| `OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v3` | Modelo completo modificado | 35B-A3B (segun nombre) | No disponible | No disponible | Origen de los tensores del parche |
| `Qwen/Qwen4-35B-A3B` | Modelo base | 35B-A3B (segun nombre) | No disponible | Apache-2.0 | Modelo original sin modificar |
| `nvidia/Qwen4-35B-A3B-NVFP4` | Modelo base cuantizado | 35B-A3B (segun nombre) | No disponible | No disponible | Destino sobre el que se aplica el parche |

## Limitaciones y advertencias

- No es un modelo completo: no puede cargarse ni ejecutarse por si solo; requiere el modelo base de destino y `textserver`.
- La alineacion de seguridad esta sustancialmente reducida, por lo que el modelo resultante es mas propenso a generar contenido danino, inexacto u ofensivo.
- Los autores del modelo de origen piden explicitamente evitar su despliegue en servicios publicos o de cara al usuario final y lo restringen a investigacion y experimentacion.
- Licencia Apache-2.0 en el repositorio, con avisos de cambios en `LICENSE` y `NOTICE.txt`; deben conservarse al redistribuir.
- La opcion `--uncensored` esta desactivada por defecto en `textserver`; activarla cambia el comportamiento del sistema.
- No se documentan sesgos, idiomas, contexto ni rendimiento especificos de este parche.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin senales de validacion por la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/baker76/textserver-models
- Modelo de origen del parche: https://huggingface.co/OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v3
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo base cuantizado de destino: https://huggingface.co/nvidia/Qwen4-35B-A3B-NVFP4
- Heretic (herramienta de ablacion): https://github.com/p-e-w/heretic
- Nibbler (proyecto original): https://github.com/HelgeMagnusKeck/Nibbler

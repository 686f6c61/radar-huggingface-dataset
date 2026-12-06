# manateelazycat/MiniCPM5-2B-AIPod

## Resumen

MiniCPM5-2B-AIPod es un paquete de distribucion de los pesos oficiales MiniCPM5-2B en cuantizacion Q8_0, empaquetados en formato GGUF para su ejecucion con llama.cpp sobre dispositivos NVIDIA Jetson (AGX Thor / T5000 y AGX Orin). Lo publica el usuario manateelazycat dentro del ecosistema LazyCat AI Pod, y no se trata de un modelo entrenado por el autor, sino de una redistribucion con empaquetado especifico para hardware embebido. El modelo base es MiniCPM5-2B de OpenBMB, con 2.516.756.480 parametros totales segun los safetensors publicados.

El repositorio incluye los pesos, una imagen de runtime especifica por plataforma (Docker-save), un paquete de instalacion LPK de 58.368 bytes y artefactos de verificacion (informe de aceptacion, identidades de artefactos con SHA256 y codigo fuente completo). La propuesta de valor es la reproducibilidad: todas las descargas estan fijadas por commit, tamano y hash, y la inferencia se ejecuta de forma offline con el modelo montado en modo de solo lectura.

Es relevante para quien despliegue modelos en edge o en dispositivos Jetson con requisitos de cadena de suministro verificable. No aporta mejoras de entrenamiento ni de arquitectura sobre el modelo original; su interes esta en el empaquetado, la verificacion criptografica y la integracion con el control plane de LazyCat.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base MiniCPM5-2B, transformer; la model card no detalla la arquitectura) |
| Parametros totales | 2.516.756.480 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (unica incluida en este repositorio) |
| Idiomas soportados | no disponible |
| Licencia | other (los pesos originales son Apache-2.0; cada componente de terceros conserva su licencia) |
| Formato de pesos | GGUF (libreria llama.cpp) |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base. Se sabe que MiniCPM5-2B es un modelo conversacional de aproximadamente 2.500 millones de parametros y que este repositorio distribuye los pesos oficiales en Q8_0 para llama.cpp. No se detallan datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF o DPO.

La innovacion tecnica de este paquete no esta en el modelo sino en la distribucion: artefactos fijados por commit, tamano y SHA256; un LPK que selecciona una plataforma (AGX Thor / T5000 o AGX Orin) y descarga tanto los pesos como el runtime especifico de hardware; verificacion del control plane externo antes del arranque; y ejecucion offline con montaje de solo lectura. Se advierte explicitamente de no instalar un archivo de runtime como si fueran pesos del modelo.

## Capacidades

- Generacion de texto conversacional (la model card se etiqueta como conversational).
- Inferencia offline sobre llama.cpp en dispositivos Jetson.
- Despliegue verificado con cadena de suministro auditable (hashes SHA256, tamanos y commits fijados).
- Seleccion de runtime especifico por plataforma de hardware dentro del AI Pod.
- No se documentan en la informacion disponible capacidades de vision, audio, tool calling, agentes, modo thinking ni multilingues especificas.

## Casos de uso

- Asistentes conversacionales en edge: el modelo se ejecuta en local sobre Jetson con llama.cpp, sin conexion a internet, lo que encaja en entornos con requisitos de privacidad o conectividad intermitente.
- Despliegue en flotas de dispositivos Jetson: el LPK y los runtimes por plataforma permiten estandarizar la instalacion en AGX Thor / T5000 y AGX Orin con verificacion de integridad en cada arranque.
- Entornos con cadena de suministro regulada: los artefactos fijados por SHA256 y el informe de aceptacion facilitan auditorias de que binario y que pesos se ejecutan realmente.
- Prototipado rapido en hardware embebido: al estar en GGUF Q8_0, se puede integrar con llama.cpp y comparar comportamiento frente a otras cuantizaciones del modelo original.
- Kioscos o interfaces conversacionales sin red: la inferencia offline con montaje de solo lectura reduce la superficie de ataque y el mantenimiento remoto.
- Base para evaluacion interna de modelos pequenos: 2.500 millones de parametros permiten probar pipelines de prompting y evaluacion en hardware de bajas prestaciones antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 2.516.756.480 parametros en Q8_0 el peso de los pesos ronda los 2,5 GB, a lo que hay que sumar overhead de contexto y runtime de llama.cpp.
- GPU objetivo segun la model card: NVIDIA Jetson AGX Thor / T5000 y AGX Orin.
- Cabe en GPU consumer: no confirmado en la informacion disponible; por tamano, un modelo de 2,5 B en Q8_0 es compatible con GPUs consumer con suficiente memoria, pero no se documenta soporte.
- Opciones de despliegue: llama.cpp (libreria declarada), runtime especifico del AI Pod por plataforma y paquete LPK de LazyCat.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Enfoque |
|---|---|---|---|---|---|
| MiniCPM5-2B-AIPod (este) | 2.516.756.480 | no disponible | Q8_0 GGUF | other (base Apache-2.0) | Paquete verificado para Jetson |
| openbmb/MiniCPM5-2B-GGUF | ~2,5 B | no disponible | varias GGUF | Apache-2.0 | Pesos oficiales del modelo base |
| Otros modelos ~2-3 B en GGUF | no disponible | no disponible | varias | variable | no disponible |

La comparativa relevante es con el repositorio oficial de OpenBMB: misma base de pesos, pero este paquete anade runtimes por plataforma, verificacion SHA256 y el LPK de instalacion. Para uso general fuera de Jetson, el repositorio oficial es la opcion directa.

## Limitaciones y advertencias

- No es un modelo nuevo: cualquier limitacion del MiniCPM5-2B original (sesgos, alucinacion, cobertura idiomatica) se hereda sin cambios.
- La licencia del repositorio figura como "other"; los pesos base son Apache-2.0, pero los componentes de terceros conservan sus propias licencias y deben revisarse antes de uso comercial.
- Solo se distribuye Q8_0; no hay variantes mas ligeras para dispositivos con menos memoria.
- El paquete esta atado a plataformas Jetson concretas (AGX Thor / T5000 y AGX Orin); no se documenta soporte para GPU de escritorio o servidor.
- Riesgo operativo: instalar un archivo de runtime como si fueran pesos del modelo esta explicitamente desaconsejado por el autor.
- No se dispone de datos de benchmarks, contexto, idiomas ni latencia, lo que dificulta evaluar su idoneidad frente a alternativas.
- Repositorio con muy poca traccion (72 descargas, 0 likes) y un unico mantenedor; conviene verificar el hash de los artefactos antes de desplegar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/manateelazycat/MiniCPM5-2B-AIPod
- Modelo original: https://huggingface.co/openbmb/MiniCPM5-2B-GGUF
- Paquete LPK: cloud.lazycat.aipod.mini-cpm5-2b-v0.1.3.lpk (referenciado en la model card)
- Informe de release: release-v0.1.3.md (referenciado en la model card)
- Identidades de artefactos: release-summary-v0.1.3.json (referenciado en la model card)
- Fuente y licencias: source/mini-cpm5-2b-0.1.3.tar.gz (referenciado en la model card)
- Paquete de control: control/mini-cpm5-2b-control-0.1.3.tar.gz e imagen Docker-save control/mini-cpm5-2b-control-image-0.1.3.tar.gz (referenciados en la model card)

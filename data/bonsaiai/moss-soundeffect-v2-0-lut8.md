# bonsaiai/MOSS-SoundEffect-v2.0-lut8

## Resumen

MOSS-SoundEffect-v2.0-lut8 es una conversión cuantizada del modelo de generación de efectos de sonido OpenMOSS-Team/MOSS-SoundEffect-v2.0, publicada por el usuario bonsaiai. No se trata de un modelo nuevo ni de un reentrenamiento, sino de un empaquetado específico para ejecutar el modelo original sobre unidades de procesamiento neuronal (NPU) de AMD (XDNA2, presente en Ryzen AI Strix Point y posteriores) y sobre el Apple Neural Engine. El objetivo es permitir la inferencia local de generación de audio a partir de texto sin necesidad de convertir previamente los pesos.

La relevancia de esta ficha es acotada: el repositorio no contiene una model card descriptiva del modelo en sí, sino instrucciones de despliegue para la herramienta bonsaiai. El modelo base genera hasta 30 segundos de efectos de sonido mono a 48 kHz a partir de una descripción textual, y se distribuye bajo licencia Apache-2.0. La conversión aplica cuantización lut8 al codificador de texto, manteniendo 5 de sus 28 capas en fp16.

El tamaño total del repositorio es de 9,7 GB, aunque la descarga efectiva depende de la plataforma destino (5,75 GB para AMD XDNA2 y 3,96 GB para Apple Neural Engine). Los pesos no son compatibles con transformers, llama.cpp ni ONNX: requieren exclusivamente la librería bonsaiai.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base de generación text-to-audio; incluye codificador de texto, DiT y decodificador DAC según los artefactos del repo) |
| Parámetros totales | No disponible |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | lut8 en codificador de texto (5 de 28 capas en fp16); exportaciones fp16 y lut8 para DiT y DAC |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y exportaciones propietarias de bonsaiai (`.amd-npu2`, `.coreai`) |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo base más allá de los artefactos que componen la conversión: un codificador de texto (`bonsaiai-text-r1-lut8`), un transformer de difusión (`bonsaiai-dit-r1-lut8`) y un decodificador DAC (`bonsaiai-dac-r3-fp16` y su variante `sin-native`), además de tablas de embeddings compartidas (`sfx-tables.safetensors`). Esta composición es coherente con un pipeline de generación de audio condicionado por texto, pero no se detallan el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO.

La innovación técnica de este repositorio no reside en el entrenamiento, sino en el despliegue: la cuantización lut8 del codificador de texto y la exportación a formatos nativos de NPU (IRON para AMD XDNA2 y Core AI para Apple Neural Engine), con compilación anticipada por chip en el caso de Apple (`coreai-h13g` para M1 hasta `coreai-h17g` para M5).

## Capacidades

- Generación de efectos de sonido a partir de descripciones textuales, con hasta 30 segundos de audio mono a 48 kHz.
- Ejecución en NPU de AMD Ryzen AI (XDNA2) y en Apple Neural Engine.
- Inferencia local sin dependencia de servicios en la nube.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio de entrada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Diseño de sonido para videojuegos: generar efectos puntuales (impactos, pasos, ambientes) a partir de una descripción, ejecutando el modelo en el NPU del equipo del artista sin salir del flujo de trabajo.
- Prototipado rápido en postproducción de audio: crear borradores de efectos para maquetas antes de grabar o licenciar sonidos definitivos.
- Generación de efectos en aplicaciones de escritorio para Mac: integrar el modelo mediante la exportación Core AI en herramientas nativas de macOS 27 o posterior.
- Creación de contenido para podcasts y vídeo corto: producir efectos de ambiente o transiciones bajo demanda en un portátil con Ryzen AI.
- Investigación en generación de audio: usar la conversión como referencia para estudiar el impacto de la cuantización lut8 en la calidad del audio generado frente al modelo original.
- Demos y entornos educativos: desplegar generación de efectos de sonido en equipos sin GPU dedicada, aprovechando la NPU integrada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- AMD Ryzen AI NPU (XDNA2, Strix Point y posteriores): 8 GB de memoria de máquina, 5 GB en ejecución, 5,75 GB de descarga. Linux verificado; Windows mediante XRT no verificado.
- Apple Neural Engine (cualquier Mac con Core AI, macOS 27 o posterior): 8 GB de memoria de máquina, 2,1 GB en ejecución, 3,96 GB de descarga.
- No es compatible con GPU convencionales ni con runtimes estándar (transformers, llama.cpp, ONNX); requiere la librería bonsaiai.
- Opciones de despliegue: comando `bonsaiai-audio generate -m MOSS-SoundEffect-v2.0-lut8`, o descarga manual por carpeta con `hf download` (`amd-xdna2/*` o `coreai/*`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Licencia | Despliegue |
|---|---|---|---|---|
| MOSS-SoundEffect-v2.0-lut8 (esta ficha) | Text-to-audio cuantizado | No disponible | Apache-2.0 | NPU AMD XDNA2 y Apple Neural Engine vía bonsaiai |
| OpenMOSS-Team/MOSS-SoundEffect-v2.0 | Text-to-audio original | No disponible | Apache-2.0 | Pesos originales (requiere conversión para NPU) |
| Alternativas de text-to-audio de propósito general | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El repositorio no es un modelo independiente: es una conversión que depende del modelo base OpenMOSS-Team/MOSS-SoundEffect-v2.0 y de la librería bonsaiai, sin la cual los archivos no son utilizables.
- Los archivos no funcionan con transformers, llama.cpp ni ONNX; el `config.json` incluido es una lista de contenidos de bonsaiai, no una configuración de transformers.
- La cuantización lut8 del codificador de texto puede degradar la fidelidad de la generación respecto al modelo original; no se aportan métricas que lo cuantifiquen.
- Duración máxima de 30 segundos y audio mono a 48 kHz.
- El soporte en Windows mediante XRT no ha sido verificado por el autor.
- Idiomas soportados no documentados.
- Riesgo de sesgos y alucinaciones inherente al modelo base: no evaluado en la información disponible.
- Licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y de los artefactos derivados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/bonsaiai/MOSS-SoundEffect-v2.0-lut8
- Modelo base: https://huggingface.co/OpenMOSS-Team/MOSS-SoundEffect-v2.0
- Librería bonsaiai: https://github.com/shibukawa/bonsaiai

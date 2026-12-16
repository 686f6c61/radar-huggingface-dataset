# HorizonRobotics/HWM-0-DexJoCo

## Resumen

HWM-0-DexJoCo es un checkpoint de política robótica publicado por HorizonRobotics para la evaluación simulada de DexJoCo, una tarea de manipulación con manos robóticas diestras. El repositorio, etiquetado con el pipeline `robotics` y la librería `hwm`, incluye el checkpoint de la política, configuraciones de inferencia para brazo derecho y bimanual, un codificador de texto congelado y un VAE de vídeo.

El modelo se distribuye en formato safetensors con un tamaño de repositorio de 17,3 GB, lo que sugiere un modelo de difusión o de política condicionada por texto y vídeo de escala media-grande. No se dispone de información sobre arquitectura interna, número de parámetros, longitud de contexto ni licencia, ya que la model card es mínima y solo documenta el procedimiento de verificación de integridad mediante `SHA256SUMS`.

Su relevancia radica en que proporciona pesos listos para evaluación en simulación de una política de manipulación diestra, un campo donde la mayoría de los modelos publicados son de investigación y con documentación escasa. Para desarrolladores e investigadores en robótica, este snapshot permite reproducir experimentos de control bimanual en DexJoCo sin necesidad de entrenar desde cero.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura interna del modelo en la documentación disponible. Los artefactos incluidos en el snapshot (checkpoint de política, configuraciones de inferencia para brazo derecho y bimanual, codificador de texto congelado y VAE de vídeo) indican un sistema de política condicionada por texto y por observaciones visuales, probablemente basado en un modelo generativo de tipo difusión o flow matching, pero no se confirma el tipo exacto ni el número de parámetros.

Tampoco se documentan los datos de entrenamiento, el número de tokens o episodios, la composición del dataset ni si se emplearon técnicas de ajuste como RLHF o DPO. La única información verificable es que el snapshot está destinado a la evaluación simulada en DexJoCo y que incluye un fichero `SHA256SUMS` para verificar la integridad de la descarga manual.

## Capacidades

- Generación de acciones de control para manipulación robótica en simulación (DexJoCo).
- Control de brazo derecho y control bimanual, según las configuraciones de inferencia incluidas.
- Condicionamiento por texto mediante un codificador de texto congelado.
- Procesamiento de observaciones visuales mediante un VAE de vídeo incluido en el snapshot.
- Verificación de integridad de pesos mediante `SHA256SUMS`.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingüismo.

## Casos de uso

- Evaluación de políticas de manipulación diestra en DexJoCo: el snapshot permite cargar el checkpoint y ejecutar rollouts en el simulador para medir tasas de éxito en tareas de agarre y manipulación con mano robótica.
- Reproducción de experimentos bimanuales: las configuraciones de inferencia bimanual incluidas permiten replicar experimentos de coordinación entre dos brazos sin reentrenar la política.
- Benchmarking de políticas robóticas: sirve como línea base para comparar nuevas políticas entrenadas en el mismo entorno simulado.
- Investigación en condicionamiento por lenguaje para robótica: el codificador de texto congelado permite estudiar cómo las instrucciones en lenguaje natural modulan las acciones generadas.
- Desarrollo de pipelines de inferencia visual: el VAE de vídeo incluido puede reutilizarse para comprimir observaciones visuales en otros experimentos de control.
- Validación de infraestructura de despliegue: el tamaño de 17,3 GB y el formato safetensors permiten probar pipelines de carga y verificación de integridad en entornos de investigación antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repositorio (17,3 GB) incluye checkpoint, codificador de texto, VAE de vídeo y configuraciones, por lo que la VRAM necesaria depende de la arquitectura interna, que no se documenta.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: la librería indicada es `hwm`, con pipeline `robotics`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (políticas robóticas para manipulación diestra en simulación) con datos suficientes para establecer una comparativa.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos ni riesgos de alucinación, pero al tratarse de una política robótica, los fallos en la generación de acciones pueden traducirse en comportamientos inseguros en entornos físicos si se traslada fuera de simulación.
- El modelo está destinado a evaluación simulada en DexJoCo; no se documenta su transferencia a robots reales.
- No se especifica la licencia, por lo que el uso comercial y la redistribución quedan sin definir y deben consultarse con el autor antes de cualquier despliegue.
- No se documentan los idiomas soportados por el codificador de texto congelado.
- La documentación es mínima: no hay información sobre arquitectura, parámetros, datos de entrenamiento ni métricas, lo que dificulta la evaluación rigurosa.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.
- La fecha de creación indicada es 2026-12-16, posterior a la fecha habitual de consulta; conviene verificar la autenticidad y procedencia del snapshot.

## Enlaces

- Hugging Face: https://huggingface.co/HorizonRobotics/HWM-0-DexJoCo
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.

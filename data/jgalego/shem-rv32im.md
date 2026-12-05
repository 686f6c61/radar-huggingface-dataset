# jgalego/shem-rv32im

## Resumen

shem RV32IM es un artefacto de pesos en formato safetensors que representa una CPU RISC-V de 32 bits con extensiones I y M (RV32IM) compilada directamente en los pesos de una red neuronal. No se trata de un modelo de lenguaje ni de un modelo entrenado: lo desarrolla el autor independiente jgalego como parte del proyecto shem, un "vCPU neuronal" que ejecuta contenedores y máquinas virtuales dentro de los pesos de un modelo. El repositorio publicado corresponde a los pesos para shem 0.4.0.

El problema que resuelve es la emulación exacta de una CPU mediante cómputo neuronal: cada instrucción del conjunto RV32IM se ejecuta en un único forward pass, sin aproximaciones. El compilador de pesos transforma las 48 instrucciones del ISA, descritas como datos, en tablas de búsqueda y enrutamiento de las capas lineales de la red. La decodificación es una capa que cuenta bits no coincidentes, los operandos son lecturas de atención sobre un banco de registros y los resultados se enrutan según la instrucción decodificada.

Es relevante porque demuestra una vía alternativa para ejecutar código de forma determinista dentro de una red neuronal, con verificación bit a bit frente a un intérprete de referencia. El modelo tiene 77.744 parámetros en 18 tensores en float64, un tamaño de repositorio de 0,0 GB y licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal con capas lineales, gating, clamps y atencion one-hot; estado de memoria en capas Gated DeltaNet (delta-rule) |
| Parametros totales | 77.744 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en float64) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (model.safetensors, 18 tensores, float64) |

## Arquitectura y entrenamiento

La arquitectura no se entrena: los pesos se generan mediante un compilador que traduce el conjunto de instrucciones RV32IM (48 instrucciones descritas como datos) a las tablas de búsqueda y enrutamiento de las capas lineales de la red. La decodificación se implementa como una capa que cuenta bits no coincidentes, los operandos se obtienen mediante atención one-hot sobre un banco de registros y los resultados se enrutan según la instrucción decodificada. La red emplea únicamente mapas lineales, gating, clamps y atención one-hot, todo en float64, de modo que cada valor calculado es exacto.

La memoria y los registros residen en estado delta-rule, con capas Gated DeltaNet que actúan como memoria. El autor verifica la equivalencia funcional frente a su intérprete de referencia: las 60 pruebas oficiales riscv-tests (rv32ui, rv32um, rv32ua) terminan en el mismo estado, y también programas aleatorios, snapshots reanudados desde el intérprete de referencia, contenedores bifurcados y un kernel Linux sin MMU ejecutando un comando de shell (unas 180.000 instrucciones, incluidos los 64 MiB de RAM). En GPU, los modos eager, compilado y CUDA graphs son bit-exactos frente a la CPU.

## Capacidades

- Ejecución exacta de instrucciones RV32IM: una instrucción por forward pass, con equivalencia bit a bit frente al intérprete de referencia.
- Emulación de CPU completa con memoria y registros en estado delta-rule.
- Soporte de snapshots y reanudación de estado desde el intérprete de referencia.
- Soporte de bifurcación de contenedores (forking).
- Ejecución de un kernel Linux sin MMU con comandos de shell.
- Ejecución determinista en GPU con modos eager, compilado y CUDA graphs.
- No dispone de tool calling, agentes, capacidades multilingües ni generación de texto: no es un modelo de lenguaje.

## Casos de uso

- Verificación de equivalencia de emuladores: usar los pesos como oráculo neuronal para comprobar que un emulador RV32IM produce los mismos estados finales que el intérprete de referencia en las 60 pruebas riscv-tests.
- Ejecución de cargas de trabajo RISC-V dentro de un modelo: desplegar programas RV32IM mediante `shem run --vcpu neural program`, aprovechando que cada instrucción se resuelve en un forward pass exacto.
- Imágenes que portan su propia CPU como capa: distribuir imágenes de contenedor con los pesos embebidos, tal como el autor indica para inspección y para imágenes que llevan su CPU como capa.
- Depuración de kernels Linux sin MMU: ejecutar comandos de shell sobre un kernel sin MMU y comparar el estado final (incluidos los 64 MiB de RAM) con el intérprete de referencia.
- Pruebas de determinismo en GPU: validar que los modos eager, compilado y CUDA graphs producen resultados bit-exactos respecto a la CPU en pipelines de CI.
- Investigación sobre cómputo neuronal determinista: estudiar cómo se codifican decodificación, lectura de registros y enrutamiento mediante capas lineales, atención one-hot y estado delta-rule.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta verificaciones de corrección (60 pruebas riscv-tests, programas aleatorios, snapshots, fork de contenedores y kernel Linux sin MMU con unas 180.000 instrucciones), sin métricas de latencia ni throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,0 GB y los pesos son 77.744 valores en float64 (aproximadamente 0,6 MB en crudo).
- GPU recomendadas: no disponible; la model card solo confirma ejecución bit-exacta en GPU en modos eager, compilado y CUDA graphs.
- Cabe en cualquier GPU consumer por tamaño de pesos, aunque no se especifican modelos concretos.
- Opciones de despliegue: servidor `shem-neural-server` (paquete `shem-neural` vía `uvx`) y el comando `shem run --vcpu neural program`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (CPU compilada en pesos neuronales).

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona y no responde a prompts.
- Los pesos están ligados a la versión 0.4.0 de shem; otras versiones pueden requerir recompilación.
- La ejecución depende del servidor `shem-neural-server`, que recompila estos mismos pesos; el repositorio es la copia publicada para inspección.
- Solo cubre el ISA RV32IM; no se documentan otras extensiones ni soporte de MMU (el kernel Linux verificado es sin MMU).
- No se documentan sesgos, alucinación ni limitaciones idiomáticas por no ser un modelo estadístico entrenado con datos.
- Licencia Apache 2.0: permite uso comercial, pero no se documentan garantías ni soporte.
- El rendimiento en producción (latencia, throughput) no está publicado, por lo que no puede dimensionarse a priori.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jgalego/shem-rv32im
- Repositorio del proyecto shem: https://github.com/JGalego/shem

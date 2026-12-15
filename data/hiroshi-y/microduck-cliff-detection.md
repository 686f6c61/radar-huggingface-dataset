# hiroshi-y/microduck-cliff-detection

## Resumen

Microduck cliff detection es un parche de software, publicado como repositorio de Hugging Face, que anade deteccion de bordes y caidas al modo autonomo del robot Microduck de Pollen Robotics. No es un modelo de aprendizaje automatico con pesos entrenados: es un conjunto de cambios en Rust sobre el firmware oficial (`autod`, `kinematics`, `configd`) que utiliza las lecturas del sensor time-of-flight (ToF) de la cabeza del robot para estimar donde esta el suelo y detener al pato antes de un borde.

El proyecto es no oficial y personal, creado por el usuario hiroshi-y, y no cuenta con revision ni respaldo de Pollen Robotics. Su motivacion es que el modo autonomo original no detecta desniveles: un haz que sobrepasa el borde de una mesa devuelve una lectura valida del suelo inferior y se interpreta como suelo transitable. El parche anade un modelo de suelo esperado por zona, deteccion de dos tipos de caida, colocacion conservadora del borde y memoria temporal de 5 s en el marco de odometria.

La relevancia es limitada pero concreta: cubre un caso de seguridad (evitar que el robot caiga de una mesa) en robotica de bajo coste con sensores ToF, y lo hace con logica determinista y ligera, sin necesidad de GPU ni de modelos neuronales. Todo el desarrollo se ha validado unicamente en el simulador MuJoCo, nunca en un robot fisico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo neuronal: parche de software en Rust sobre el firmware Microduck (modulos `autod`, `kinematics`, `configd`) con logica basada en reglas y geometria de sensores ToF |
| Parametros totales | No disponible (no aplica) |
| Parametros activos | No disponible (no aplica) |
| Longitud de contexto | No disponible (no aplica; la memoria de caidas confirmadas es de 5 s en el marco de odometria) |
| Tipos de cuantizacion | No disponible (no aplica) |
| Idiomas soportados | No disponible (documentacion en ingles y japones; el software no procesa lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (no hay pesos; se distribuye como parche `patches/microduck.patch` y escenas XML de MuJoCo) |

## Arquitectura y entrenamiento

No existe entrenamiento ni red neuronal. El parche modifica `autod/src/obstacle.rs`, `kinematics/src/tof.rs` y `docs/design/autonomous.md`, y ajusta `configd` para compilar en macOS sustituyendo `CLOCK_BOOTTIME` por `CLOCK_MONOTONIC` cuando aquel no existe. La logica se apoya en las zonas del sensor ToF orientadas hacia abajo y hacia delante.

El mecanismo tiene cuatro piezas. Primero, un suelo esperado por zona: cada zona ToF conoce el rango al que deberia encontrar el suelo, y solo se consultan zonas cuyo suelo este a menos de 1,0 m, de modo que una sala abierta no se confunde con un precipicio. Segundo, dos tipos de caida: un retorno mas de 5 cm por debajo del suelo esperado (`Zone::Drop` en `kinematics`) y la ausencia de retorno en una zona que espera suelo cercano. Tercero, colocacion conservadora: la caida se situa en el ultimo punto de suelo visto a lo largo de su rumbo, no donde impacto el haz, para que el robot frene antes del borde. Cuarto, memoria: las caidas confirmadas se conservan 5 s en el marco de odometria, porque con la cabeza nivelada el robot no ve el suelo en los ultimos 0,78 m frente a el.

La evasion reutiliza el mismo comportamiento que para obstaculos, con un margen extra de 10 cm: el robot se detiene a unos 0,30 m del borde y gira. El diseno completo esta documentado en `docs/design/autonomous.md`, seccion Drops, dentro del parche.

## Capacidades

- Deteccion de bordes de mesa y desniveles mediante el sensor ToF de la cabeza del Microduck.
- Distincion entre dos tipos de caida: retorno mas profundo que el suelo esperado (mas de 5 cm) y ausencia de retorno en zona con suelo cercano.
- Estimacion de suelo esperado por zona, con filtro de zonas cuyo suelo este a menos de 1,0 m.
- Colocacion conservadora del borde en el ultimo punto de suelo visto a lo largo del rumbo del haz.
- Memoria de caidas confirmadas durante 5 s en el marco de odometria.
- Evasion con el mismo comportamiento que para obstaculos, con margen adicional de 10 cm y parada a unos 0,30 m del borde.
- Integracion con el modo autonomo (`autod`) y con el simulador MuJoCo mediante escenas XML (`scene_table.xml`, `scene_table_large.xml`).
- No incluye generacion de texto, razonamiento, codigo, vision, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Evasion de bordes en modo autonomo sobre una mesa: el robot recorre una superficie elevada, detecta el borde mediante las zonas ToF inferiores y se detiene a unos 0,30 m antes de girar, evitando la caida que ocurre con el firmware original.
- Validacion en simulacion MuJoCo: uso de `scene_table.xml` (mesa de 2,0 x 1,6 m con una caja) y `scene_table_large.xml` (mesa de 3,5 x 3,0 m) para reproducir el comportamiento antes de tocar hardware real.
- Desarrollo de robotica de bajo coste con sensores ToF: el enfoque sirve como referencia para implementar deteccion de precipicios con logica determinista y sin GPU en robots pequenos.
- Prototipado de reglas de seguridad en navegacion: el modelo de suelo esperado por zona y la colocacion conservadora del borde son patrones reutilizables en otros robots con sensores de distancia orientados hacia abajo.
- Investigacion sobre percepcion de desniveles con ToF: el parche documenta casos conocidos de fallo (superficies oscuras, brillantes, transparentes, luz solar intensa) que resultan utiles como lista de pruebas para experimentos con sensores.
- Base para pruebas de regresion en simulacion: los cambios en `autod/src/obstacle.rs` y `kinematics/src/tof.rs` permiten comparar el comportamiento con y sin deteccion de caidas sobre los mismos escenarios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica evidencia de funcionamiento es el video de demostracion `media/demo.mp4`, grabado en el simulador MuJoCo sobre una mesa de 3,5 x 3,0 m con el suelo a 70 cm por debajo, en el que el robot camina un metro o mas hacia un borde, se detiene antes y gira.

## Requisitos de hardware

- VRAM: no aplica; no hay modelo neuronal ni pesos que cargar.
- GPU: no se requiere GPU. El parche es logica en Rust ejecutada en la CPU del robot o del simulador.
- Hardware objetivo: robot Microduck de Pollen Robotics con su sensor ToF de cabeza, o un equipo capaz de ejecutar el simulador MuJoCo.
- Compatibilidad de compilacion: el parche anade soporte para macOS en `configd` (`CLOCK_MONOTONIC` donde no existe `CLOCK_BOOTTIME`), de modo que el simulador puede ejecutarse en un Mac.
- Despliegue: no aplica vLLM, llama.cpp, Ollama ni TGI. La instalacion consiste en clonar `microduck` en el commit `600d1236da80cde78352cdf07cb6efb3da3f2020`, clonar `microduck_rl` en el commit `29fe1f1a50ba2f05f196c3979da8b42622413d21` y aplicar `patches/microduck.patch`.
- Latencia y throughput: no disponibles. La memoria de caidas es de 5 s y el margen de parada es de unos 0,30 m, pero no se publican cifras de latencia.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada alternativas comparables de deteccion de bordes con ToF para el Microduck ni parches equivalentes para su modo autonomo.

## Limitaciones y advertencias

- Proyecto no oficial y personal: no esta creado, revisado ni respaldado por Pollen Robotics, y no forma parte del software oficial de Microduck.
- Validado unicamente en el simulador MuJoCo, nunca en un robot fisico; las lecturas ToF reales, la marcha real y las superficies reales pueden comportarse de forma distinta.
- No garantiza que el robot no caiga: reduce la probabilidad, no la elimina.
- Bordes no vistos: un robot colocado justo en un borde o que gira hacia un borde cercano puede caminar fuera antes de que un haz lo alcance.
- Bordes laterales o traseros: los haces ToF solo miran hacia delante y hacia abajo; caminar hacia atras, girar sobre el sitio o desplazarse de lado cerca de un borde no esta cubierto.
- Superficies con lecturas deficientes: tapas negras u oscuras, brillantes, especulares o transparentes, bordes con reborde o mantel colgante, y luz solar intensa pueden producir lecturas ToF erroneas o ausentes.
- Escalones pequenos: una caida de menos de 5 cm se interpreta como suelo.
- Fallos mecanicos o de software: un empujon, un resbalon o un tropiezo que detenga el sensor o el software anula la proteccion.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el software se entrega tal cual, sin garantia de ningun tipo (secciones 7 y 8), y el autor declina responsabilidad por danos al robot, a otros bienes o a personas.
- Recomendaciones de seguridad del autor: empezar en el suelo o en una superficie baja con algo blando debajo de los bordes, permanecer junto al robot con una mano preparada, desactivar la autonomia con `robotctl autonomous off` antes de alejarse y no dejar nunca al robot caminando sobre una mesa o superficie elevada sin vigilancia.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/hiroshi-y/microduck-cliff-detection
- Video de demostracion: https://huggingface.co/hiroshi-y/microduck-cliff-detection/resolve/main/media/demo.mp4
- Proyecto Microduck (Pollen Robotics): https://github.com/pollen-robotics/microduck
- Entorno de simulacion Microduck RL: https://github.com/pollen-robotics/microduck_rl

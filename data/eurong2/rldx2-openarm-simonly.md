# Eurong2/rldx2-openarm-simonly

## Resumen

RLDX-2 OpenArm sim-only es un conjunto de políticas robóticas de manipulación bimanual derivadas de RLDX-2 (release 2026-11, con backbone Cosmos3-Nano) y ajustadas mediante fine-tuning para el robot OpenArm. El autor, Eurong2, publica cinco ejecuciones de entrenamiento realizadas íntegramente en simulación, sin usar ningún dato de robot real, como línea base sim-only para un bucle real2sim2real. El modelo produce comandos articulares de 28 dimensiones en secuencias de 32 pasos a 20 Hz, a partir de una instrucción en lenguaje natural y de observaciones visuales.

La relevancia de este repositorio es metodológica: separa experimentalmente el efecto de usar solo RGB frente a RGB con render del robot, el efecto de aumentar la variedad de puntos de vista y condiciones de iluminación, y el efecto de entrenar con episodios de fallo etiquetados con un marcador de resultado. Cada ejecución se entrenó durante 60.000 pasos con batch 32 y solo se conserva el checkpoint de 60.000 pasos. El repositorio ocupa 476 GB y los pesos se almacenan en formato DCP de PyTorch.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Política de difusión/flow sobre backbone Cosmos3-Nano (heredada de RLDX-2); detalles exactos no disponibles |
| Parámetros totales | No disponible |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos DCP; no se publican GGUF ni safetensors cuantizados) |
| Idiomas soportados | No disponibles (instrucciones en inglés en los ejemplos de la model card) |
| Licencia | No disponible |
| Formato de pesos | DCP de PyTorch (`.metadata` y ficheros `__*_0.distcp`) |
| Horizonte de acción | 32 pasos a 20 Hz |
| Dimensión de acción | 28 comandos articulares |
| Entradas | RGB (y render del robot en las ejecuciones `oursie`), estado de 28 dimensiones, caption |
| Pasos de entrenamiento | 60.000 por ejecución, batch 32 |

## Arquitectura y entrenamiento

RLDX-2 es un modelo robótico cuyo backbone es Cosmos3-Nano, reutilizado aquí como política bimanual para OpenArm. La política se condiciona en una instrucción textual y en observaciones de estado y visión, y predice secuencias de 32 acciones de 28 dimensiones a 20 Hz. El servidor de inferencia acepta un parámetro `num_steps` (valor por defecto 4) y `guidance` (valor por defecto 3.0), lo que es coherente con una formulación generativa con guiado por classifier-free guidance, aunque la model card no explicita el algoritmo de difusión.

Los datos de entrenamiento son exclusivamente simulados. La ejecución base usa 7.412 episodios de pick-and-place con aumento de posición v5, con un máximo de 20 episodios por par (objeto, hueco de contenedor) dentro de un cuadrado de inicio de 5 cm × 5 cm y la cabeza fijada a pitch 1.126 rad. Dos ejecuciones usan 14.826 re-renders de los mismos episodios exitosos moviendo la cabeza (pitch 0,80–1,32 rad, yaw ±0,15 rad) y aleatorizando luz, suelo y color de mesa, sin incluir los originales de cabeza fija. Una quinta ejecución añade 1.094 episodios de fallo simulados de 8 tipos, con prefijo `Outcome: success. ` o `Outcome: failure. ` en el caption. En todas se aplica una aumentación RGB en el split de entrenamiento: recorte de área 0,9 redimensionado a la resolución original y escalado de brillo, contraste y saturación por U(0,8, 1,2).

## Capacidades

- Generación de comandos articulares bimanuales de 28 dimensiones en secuencias de 32 pasos a 20 Hz.
- Control guiado por instrucción en lenguaje natural (caption), por ejemplo `Move the bottle to the container`.
- Condicionamiento en estado propioceptivo de 28 dimensiones e imagen RGB.
- Variante condicionada en render del robot (`oursie`), que añade la imagen renderizada del propio robot a la observación.
- Variante condicionada en marcador de resultado (`oa_v5sq20sf_oursie_rel_b32_60k`), que requiere prefijar el caption con `Outcome: success. ` o `Outcome: failure. `.
- Servido mediante API HTTP (`POST /act`) que devuelve listas de acciones.
- No se documentan capacidades de tool calling, agentes, visión general fuera del bucle de política ni razonamiento multimodal entendido como LLM.

## Casos de uso

- Línea base sim-only para evaluación comparativa: las cinco ejecuciones permiten medir la brecha entre entrenamiento solo en simulación y entrenamiento con datos reales antes de abordar un bucle real2sim2real.
- Estudio de ablación de observación visual: comparar `norender` frente a `oursie` aísla el impacto de incluir el render del robot en la política.
- Evaluación de robustez a cambios de punto de vista e iluminación: las ejecuciones `nk` con re-renders a pitch 0,80–1,32 rad y yaw ±0,15 rad sirven para medir degradación frente a cambios de cámara y color de escena.
- Aprendizaje con episodios de fallo: la variante `sf` permite estudiar si mostrar explícitamente ejemplos negativos con marcador de resultado mejora la tasa de éxito de la política.
- Despliegue como servidor de política en un bucle de control a 20 Hz: el endpoint `POST /act` recibe estado de 28 dimensiones, RGB en base64 y caption, y devuelve 32 acciones por elemento, integrable en un planificador de robot o simulador.
- Generación de datos sintéticos de evaluación: las políticas entrenadas solo en simulación pueden ejecutarse sobre nuevas escenas simuladas para filtrar configuraciones antes de probar en hardware.
- Investigación de transferencia sim-a-real en robots bimanuales de brazo abierto: el repositorio está etiquetado para OpenArm, un formato bimanual de bajo coste, y aporta configuraciones de entrenamiento reproducibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del checkpoint de 60.000 pasos no se detalla y el repositorio completo ocupa 476 GB, por lo que la huella de inferencia no puede calcularse a partir de los datos publicados.
- GPU recomendadas: no disponible. El nombre de las ejecuciones (`slurm/...`, `config.yaml` con rutas de clúster) sugiere entrenamiento en clúster, pero no se especifica modelo de GPU ni número de dispositivos.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: servidor propio `rj/policy_server_openarm.py` con el código de https://github.com/EuroMinyoung186/openarm-mine (`base/`), invocado como `.venv/bin/python rj/policy_server_openarm.py <run dir> 60000 <port> [num_steps=4] [guidance=3.0]`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles. La política controla a 20 Hz con 32 pasos por predicción, pero no se publican tiempos de servidor.

## Comparativa con modelos similares

No se han publicado comparativas en la información disponible. Los modelos comparables de la misma categoría (políticas robóticas bimanuales basadas en modelos generativos, por ejemplo otros entrenamientos de RLDX-2 sobre el robot OpenArm) no aparecen referenciados en la model card.

## Limitaciones y advertencias

- Entrenamiento exclusivamente simulado: la model card indica explícitamente que no se usó ningún dato de robot real, por lo que el rendimiento en hardware real está sin verificar.
- Solo se conserva el checkpoint de 60.000 pasos de cada ejecución; no hay checkpoints intermedios para análisis de curvas de aprendizaje.
- Licencia no disponible: no se especifican condiciones de uso comercial ni de redistribución.
- Idiomas no disponibles: el repo no declara conjunto de idiomas; los captions de ejemplo están en inglés.
- Variante `sf` con interfaz de caption distinta: requiere prefijar `Outcome: success. ` o `Outcome: failure. `; usar el caption sin prefijo en esa ejecución cambia la condición de entrenamiento.
- Variantes `oursie`: exigen enviar además la imagen renderizada del robot en el campo `render`; las variantes `norender` no la necesitan.
- Recorte de imagen en el servidor: la política toma internamente el recorte central de área 0,9, por lo que debe enviarse la imagen completa de cámara, no una ya recortada.
- Alcance limitado a OpenArm: la dimensión de acción es fija en 28 comandos y el horizonte en 32 pasos a 20 Hz; no es trasladable a otras morfologías sin reentrenamiento.
- Tarea limitada: las ejecuciones son pick-and-place en simulación; no se documentan otras habilidades.
- Riesgo de alucinación de acciones: no aplica en sentido lingüístico, pero la política puede producir comandos fuera de distribución ante escenas o instrucciones alejadas de la distribución de entrenamiento (pitch de cabeza fijado a 1.126 rad o al rango 0,80–1,32 rad según ejecución).
- Sin datos de benchmarks ni de precisión: no es posible cuantificar el gap sim-a-real con la información publicada.

## Enlaces

- Hugging Face: https://huggingface.co/Eurong2/rldx2-openarm-simonly
- Código: https://github.com/EuroMinyoung186/openarm-mine
